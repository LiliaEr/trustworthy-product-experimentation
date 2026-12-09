"""Offline reference cases for SQL27's proposed parameter/mapping contract.

These tests exercise local bag-of-events and dependency models, not GoogleSQL.
No BigQuery client, credentials, execution helper or source records are used.
"""
import math
import unittest
from collections import Counter, defaultdict

SLOTS = ('string_value', 'int_value', 'float_value', 'double_value')
SAFE_FLOAT_INTEGER = 2**53 - 1


def parameter(key, slot=None, value=None, **extra):
    fields = {k: None for k in SLOTS}
    if slot is not None:
        fields[slot] = value
    fields.update(extra)
    return key, fields


def event(level=1, name='One', *, storage='int_value', kind='level_start', month='2018-06'):
    return {'event_name': kind, 'month': month, 'parameters': [
        parameter('level', storage, level), parameter('level_name', 'string_value', name)]}


def extract(record):
    """Independent reference: accept one key, then one typed usable value."""
    grouped = {key: [v for k, v in record['parameters'] if k == key]
               for key in ('level', 'level_name')}
    level_rows, name_rows = grouped['level'], grouped['level_name']
    present = tuple(bool(grouped[k]) for k in ('level', 'level_name'))
    nonnull = tuple(any(any(v[s] is not None for s in SLOTS) for v in grouped[k])
                    for k in ('level', 'level_name'))
    normalized_level = None
    raw_level = None
    name = None
    if len(level_rows) == 1:
        values = [(s, level_rows[0][s]) for s in SLOTS if level_rows[0][s] is not None]
        if len(values) == 1:
            slot, x = values[0]
            if slot == 'int_value' and -(2**63) <= x <= 2**63 - 1:
                normalized_level, raw_level = x, (slot, x)
            elif slot in ('float_value', 'double_value'):
                if math.isfinite(x) and x.is_integer() and abs(x) <= SAFE_FLOAT_INTEGER:
                    normalized_level, raw_level = int(x), (slot, x)
    if len(name_rows) == 1:
        values = [(s, name_rows[0][s]) for s in SLOTS if name_rows[0][s] is not None]
        if len(values) == 1 and values[0][0] == 'string_value' and values[0][1].strip():
            name = values[0][1]  # exact original: no trimming/case normalization
    return {'present': present, 'nonnull': nonnull, 'level': normalized_level,
            'raw_level': raw_level, 'name': name,
            'joint_valid': normalized_level is not None and name is not None,
            'duplicate_level': len(level_rows) > 1, 'duplicate_name': len(name_rows) > 1}


def pairs(records, *, raw=False):
    out = Counter()
    for r in records:
        x = extract(r)
        if x['joint_valid']:
            out[(x['raw_level'] if raw else x['level'], x['name'])] += 1
    return out


def dependencies(pair_counts):
    levels, names = defaultdict(set), defaultdict(set)
    for level, name in pair_counts:
        levels[level].add(name)
        names[name].add(level)
    bad_levels = {k for k, v in levels.items() if len(v) > 1}
    bad_names = {k for k, v in names.items() if len(v) > 1}
    return {'distinct_levels': len(levels), 'distinct_names': len(names),
            'distinct_pairs': len(pair_counts), 'ambiguous_levels': len(bad_levels),
            'ambiguous_names': len(bad_names),
            'affected_level': sum(n for (l, _), n in pair_counts.items() if l in bad_levels),
            'affected_name': sum(n for (_, name), n in pair_counts.items() if name in bad_names),
            'affected_either': sum(n for (l, name), n in pair_counts.items()
                                   if l in bad_levels or name in bad_names)}


def rate(numerator, denominator):
    return None if denominator == 0 else numerator / denominator


class ParameterCases(unittest.TestCase):
    def test_four_presence_categories_conserve_source_rows(self):
        rs = [event(), {'parameters': [parameter('level', 'int_value', 1)]},
              {'parameters': [parameter('level_name', 'string_value', 'A')]}, {'parameters': []}]
        counts = Counter(extract(r)['present'] for r in rs)
        self.assertEqual(counts, {(True, True): 1, (True, False): 1,
                                  (False, True): 1, (False, False): 1})
        self.assertEqual(sum(counts.values()), len(rs))

    def test_present_null_is_not_missing_or_nonnull(self):
        x = extract({'parameters': [parameter('level'), parameter('level_name')]})
        self.assertEqual(x['present'], (True, True))
        self.assertEqual(x['nonnull'], (False, False))
        self.assertFalse(x['joint_valid'])

    def test_duplicate_level_key_rejected_even_equal(self):
        r = event(); r['parameters'].append(parameter('level', 'int_value', 1))
        self.assertTrue(extract(r)['duplicate_level'])
        self.assertIsNone(extract(r)['level'])
        self.assertEqual(pairs([r]), {})

    def test_duplicate_name_key_rejected_even_equal(self):
        r = event(); r['parameters'].append(parameter('level_name', 'string_value', 'One'))
        self.assertTrue(extract(r)['duplicate_name'])
        self.assertIsNone(extract(r)['name'])

    def test_duplicate_key_cannot_supply_a_later_valid_value(self):
        r = event(); r['parameters'][0] = parameter('level')
        r['parameters'].append(parameter('level', 'double_value', 1.0))
        self.assertFalse(extract(r)['joint_valid'])

    def test_mixed_storage_across_records_normalizes_only_valid_rows(self):
        rs = [event(storage='int_value'), event(level=1.0, storage='float_value'),
              event(level=1.0, storage='double_value')]
        self.assertEqual(pairs(rs), {(1, 'One'): 3})
        self.assertEqual(len(pairs(rs, raw=True)), 3)

    def test_conflicting_numeric_slots_not_coalesced(self):
        r = event(); r['parameters'][0][1]['double_value'] = 1.0
        self.assertTrue(extract(r)['nonnull'][0])
        self.assertIsNone(extract(r)['level'])

    def test_conflicting_name_slots_not_coalesced(self):
        r = event(); r['parameters'][1][1]['int_value'] = 1
        self.assertTrue(extract(r)['nonnull'][1])
        self.assertIsNone(extract(r)['name'])

    def test_unexpected_level_string_is_not_parsed(self):
        r = event(level='1', storage='string_value')
        self.assertIsNone(extract(r)['level'])

    def test_unexpected_numeric_name_not_stringified(self):
        r = event(); r['parameters'][1] = parameter('level_name', 'int_value', 1)
        self.assertIsNone(extract(r)['name'])

    def test_fractional_level_rejected(self):
        for value in (1.25, -0.5):
            with self.subTest(value=value):
                self.assertIsNone(extract(event(level=value, storage='double_value'))['level'])

    def test_nonfinite_level_rejected(self):
        for x in (math.nan, math.inf, -math.inf):
            with self.subTest(value=x):
                self.assertIsNone(extract(event(level=x, storage='double_value'))['level'])

    def test_float_precision_guard_and_exact_int64(self):
        self.assertEqual(extract(event(level=2**53+1))['level'], 2**53+1)
        self.assertEqual(extract(event(level=float(2**53-1), storage='double_value'))['level'], 2**53-1)
        self.assertIsNone(extract(event(level=float(2**53), storage='double_value'))['level'])

    def test_blank_names_rejected_without_turning_into_missing_keys(self):
        for name in ('', ' ', '\t\n'):
            with self.subTest(name=name):
                x = extract(event(name=name))
                self.assertEqual(x['present'], (True, True))
                self.assertEqual(x['nonnull'], (True, True))
                self.assertIsNone(x['name'])

    def test_case_and_padding_preserved(self):
        rs = [event(name='One'), event(name=' one '), event(name='ONE')]
        self.assertEqual(len(pairs(rs)), 3)
        self.assertEqual(extract(rs[1])['name'], ' one ')
        self.assertEqual(dependencies(pairs(rs))['ambiguous_levels'], 1)

    def test_zero_31_negative_are_retained_as_technical_values(self):
        for value in (0, 31, -1):
            with self.subTest(value=value):
                self.assertEqual(extract(event(level=value))['level'], value)
                self.assertEqual(sum(pairs([event(level=value)]).values()), 1)

    def test_unrelated_parameter_does_not_change_grain_or_mapping(self):
        r = event(); r['parameters'].extend([parameter('other', 'int_value', i) for i in range(10)])
        self.assertEqual(pairs([r]), pairs([event()]))


class MappingCases(unittest.TestCase):
    def test_one_to_one(self):
        d = dependencies(pairs([event(1, 'A'), event(2, 'B')]))
        self.assertEqual((d['distinct_levels'], d['distinct_names'], d['distinct_pairs']), (2, 2, 2))
        self.assertEqual(d['affected_either'], 0)

    def test_one_to_many_counts_all_affected_events(self):
        d = dependencies(pairs([event(1, 'A')]*2 + [event(1, 'B')]*3))
        self.assertEqual((d['ambiguous_levels'], d['ambiguous_names']), (1, 0))
        self.assertEqual(d['affected_level'], 5)

    def test_many_to_one(self):
        d = dependencies(pairs([event(1, 'A'), event(2, 'A')]))
        self.assertEqual((d['ambiguous_levels'], d['ambiguous_names'], d['affected_name']), (0, 1, 2))

    def test_affected_either_does_not_double_count(self):
        d = dependencies(pairs([event(1, 'A'), event(1, 'B'), event(2, 'A')]))
        self.assertEqual(d['affected_level'] + d['affected_name'], 4)
        self.assertEqual(d['affected_either'], 3)

    def test_raw_type_ambiguity_can_collapse_without_changing_event_mass(self):
        rs = [event(1, 'A'), event(1.0, 'A', storage='double_value')]
        self.assertEqual(dependencies(pairs(rs, raw=True))['ambiguous_names'], 1)
        self.assertEqual(dependencies(pairs(rs))['ambiguous_names'], 0)
        self.assertEqual(sum(pairs(rs, raw=True).values()), sum(pairs(rs).values()))

    def test_cross_event_conflict_hidden_inside_individual_mappings(self):
        rs = [event(1, 'A', kind='level_start'), event(1, 'B', kind='level_complete')]
        for kind in ('level_start', 'level_complete'):
            self.assertEqual(dependencies(pairs([r for r in rs if r['event_name'] == kind]))['ambiguous_levels'], 0)
        self.assertEqual(dependencies(pairs(rs))['ambiguous_levels'], 1)

    def test_temporal_change_between_unambiguous_months(self):
        rs = [event(1, 'A', month='2018-06'), event(1, 'B', month='2018-07')]
        monthly = {month: pairs([r for r in rs if r['month'] == month]) for month in ('2018-06', '2018-07')}
        self.assertTrue(all(dependencies(p)['ambiguous_levels'] == 0 for p in monthly.values()))
        self.assertNotEqual(set(monthly['2018-06']), set(monthly['2018-07']))
        self.assertEqual(dependencies(pairs(rs))['ambiguous_levels'], 1)

    def test_within_month_change_detected_as_monthly_ambiguity(self):
        rs = [event(1, 'A'), event(1, 'B')]
        self.assertEqual(dependencies(pairs(rs))['ambiguous_levels'], 1)

    def test_empty_denominators(self):
        self.assertIsNone(rate(0, 0))
        self.assertEqual(rate(0, 2), 0)
        self.assertEqual(dependencies(pairs([]))['distinct_pairs'], 0)

    def test_identical_source_rows_preserve_event_weight(self):
        r = event()
        rows = [r, r, r]
        self.assertEqual(len([extract(x) for x in rows]), 3)
        self.assertEqual(pairs(rows), {(1, 'One'): 3})

    def test_monthly_pair_totals_conserve_all_period_valid_events(self):
        rs = [event(1, 'A'), event(1, 'A', month='2018-07'), event(2, 'B', month='2018-07')]
        self.assertEqual(sum(pairs(rs).values()), sum(sum(pairs([r for r in rs if r['month'] == month]).values())
                                                    for month in ('2018-06', '2018-07')))


if __name__ == '__main__':
    unittest.main()
