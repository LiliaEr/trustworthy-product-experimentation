"""Offline reference cases for proposed SQL28; no BigQuery/client/source reads."""
import json
import math
import unittest
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

SLOTS = ('string', 'int', 'float', 'double')


def p(key, slot=None, value=None, **extra):
    fields = {s: None for s in SLOTS}
    if slot is not None:
        fields[slot] = value
    fields.update(extra)
    return key, fields


def value(params, key, numeric=False, raw=False):
    records = [v for k, v in params if k == key]
    if len(records) != 1:
        return None
    slots = [(s, records[0][s]) for s in SLOTS if records[0][s] is not None]
    if len(slots) != 1:
        return None
    slot, x = slots[0]
    if not numeric:
        return x if slot == 'string' and x.strip() else None
    if slot == 'int' and -(2**63) <= x <= 2**63-1:
        return (slot, x) if raw else x
    if slot in ('float', 'double') and math.isfinite(x) and x.is_integer() and abs(x) <= 2**53-1:
        return (slot, x) if raw else int(x)
    return None


def event(user='private-user-A', board='B', screen=10, cls='Game', *, slot='int',
          family='quickplay', name='level_start_quickplay', month='2018-06-01'):
    return dict(user=user, family=family, name=name, month=month, params=[
        p('board', 'string', board), p('id', slot, screen), p('class', 'string', cls)])


def decoded(rows, raw=False):
    return [dict(r, board=value(r['params'], 'board') if r['family']=='quickplay' else None,
                 screen=value(r['params'], 'id', numeric=True, raw=raw),
                 cls=value(r['params'], 'class')) for r in rows]


def entity_summary(rows, key):
    rows = [r for r in rows if r[key] is not None]
    users_by_value = defaultdict(set); user_value_counts = Counter(); starts = Counter(); months = defaultdict(set)
    for r in rows:
        if r['user'] and r['user'].strip():
            users_by_value[r[key]].add(r['user'])
            user_value_counts[r['user'], r[key]] += 1
            starts[r['user'], r[key]] += r['name'] in ('level_start_quickplay', 'level_start')
            months[r['user'], r[key]].add(r['month'])
    per_user = Counter(u for u, _ in user_value_counts)
    return dict(event_count=len(rows), distinct_values=len({r[key] for r in rows}),
                users_per_value={k: len(v) for k, v in users_by_value.items()},
                values_per_user_hist=dict(Counter(per_user.values())),
                user_value_pairs=len(user_value_counts),
                within_user_reused_pairs=sum(n>1 for n in user_value_counts.values()),
                repeated_start_excess=sum(max(n-1, 0) for n in starts.values()),
                multi_month_pairs=sum(len(v)>1 for v in months.values()))


def fd(rows, left, right, user_scoped=False):
    sets = defaultdict(set); weights = Counter()
    for r in rows:
        if r[left] is None or r[right] is None:
            continue
        if user_scoped and (not r['user'] or not r['user'].strip()):
            continue
        determinant = (r['user'], r[left]) if user_scoped else r[left]
        sets[determinant].add(r[right]); weights[determinant] += 1
    denominator = sum(weights.values())
    affected = sum(weights[k] for k, v in sets.items() if len(v)>1)
    return dict(determinants=len(sets), eligible_events=denominator,
                degrees=Counter(len(v) for v in sets.values()), affected_events=affected,
                affected_share=None if denominator == 0 else affected/denominator)


def compare_observed_months(months):
    previous = None; out = []
    for month, values in sorted(months.items()):
        gap = None if previous is None else 12*(month.year-previous[0].year)+month.month-previous[0].month>1
        out.append((month, None if previous is None else previous[0],
                    None if previous is None else len(values-previous[1]),
                    None if previous is None else len(previous[1]-values), gap))
        previous = (month, values)
    return out


class BoardScreenTests(unittest.TestCase):
    def test_missing_parameters_do_not_drop_event(self):
        r=event(); r['params']=[]
        d=decoded([r]); self.assertEqual(len(d),1)
        self.assertIsNone(d[0]['board']); self.assertIsNone(d[0]['screen'])

    def test_present_null_differs_from_missing(self):
        params=[p('board')]
        self.assertEqual(sum(k=='board' for k,_ in params),1)
        self.assertIsNone(value(params,'board'))
        self.assertEqual(sum(any(v[s] is not None for s in SLOTS) for _,v in params),0)

    def test_duplicate_keys_even_equal_are_invalid(self):
        params=[p('board','string','B')]*2+[p('id','int',10)]*3
        self.assertIsNone(value(params,'board')); self.assertIsNone(value(params,'id',numeric=True))
        r=event(); r['params']=params
        self.assertEqual(len(decoded([r])),1)  # not 2x3 rows

    def test_conflicting_numeric_slots_not_coalesced(self):
        self.assertIsNone(value([p('id','int',10,double=10.0)],'id',numeric=True))

    def test_unexpected_types_not_coerced(self):
        self.assertIsNone(value([p('id','string','10')],'id',numeric=True))
        self.assertIsNone(value([p('board','int',10)],'board'))
        self.assertIsNone(value([p('class','int',10)],'class'))

    def test_blank_board_and_class(self):
        for v in ('',' ','\t\n'):
            with self.subTest(v=v):
                self.assertIsNone(value([p('board','string',v)],'board'))
                self.assertIsNone(value([p('class','string',v)],'class'))

    def test_exact_string_identity_preserved(self):
        self.assertEqual(value([p('board','string',' B ')],'board'),' B ')
        self.assertNotEqual(value([p('board','string','B')],'board'),value([p('board','string','b')],'board'))

    def test_mixed_screen_storage_raw_vs_normalized(self):
        rs=[event(screen=10),event(screen=10.0,slot='double')]
        a=entity_summary(decoded(rs,raw=True),'screen');b=entity_summary(decoded(rs),'screen')
        self.assertEqual((a['distinct_values'],b['distinct_values']),(2,1))
        self.assertEqual(a['event_count'],b['event_count'])

    def test_numeric_safe_integer_rules(self):
        self.assertEqual(value([p('id','int',2**53+1)],'id',numeric=True),2**53+1)
        self.assertIsNone(value([p('id','double',float(2**53))],'id',numeric=True))
        self.assertEqual(value([p('id','double',float(2**53-1))],'id',numeric=True),2**53-1)

    def test_nonfinite_and_fractional_rejected(self):
        for x in (math.nan,math.inf,-math.inf,1.5):
            with self.subTest(x=x):
                self.assertIsNone(value([p('id','double',x)],'id',numeric=True))

    def test_negative_and_zero_ids_retained_technically(self):
        for x in (-1,0):
            with self.subTest(x=x):
                self.assertEqual(value([p('id','int',x)],'id',numeric=True),x)

    def test_repeated_board_start_emissions_not_attempts(self):
        rs=decoded([event(),event(),event(name='level_end_quickplay')])
        x=entity_summary(rs,'board')
        self.assertEqual((x['event_count'],x['distinct_values'],x['user_value_pairs']),(3,1,1))
        self.assertEqual(x['repeated_start_excess'],1)
        self.assertEqual(x['within_user_reused_pairs'],1)

    def test_boards_per_user_histogram(self):
        rs=decoded([event(board='A'),event(board='B'),event(user='private-user-B',board='A')])
        x=entity_summary(rs,'board')
        self.assertEqual(x['values_per_user_hist'],{2:1,1:1})
        self.assertEqual(x['users_per_value']['A'],2)
        self.assertEqual(x['user_value_pairs'],3)

    def test_screen_reuse_global_vs_user_scoped_fd(self):
        rs=decoded([event(user='private-user-A',cls='A'),event(user='private-user-B',cls='B')])
        global_fd=fd(rs,'screen','cls');scoped=fd(rs,'screen','cls',True)
        self.assertEqual((global_fd['determinants'],global_fd['affected_share']),(1,1))
        self.assertEqual((scoped['determinants'],scoped['affected_share']),(2,0))
        self.assertEqual(entity_summary(rs,'screen')['users_per_value'],{10:2})

    def test_same_user_screen_class_ambiguity_remains(self):
        rs=decoded([event(cls='A'),event(cls='B')])
        self.assertEqual(fd(rs,'screen','cls',True)['affected_share'],1)

    def test_joint_board_screen_both_directions(self):
        rs=decoded([event(board='A',screen=1),event(board='A',screen=2),event(board='B',screen=2)])
        self.assertEqual(fd(rs,'board','screen')['affected_events'],2)
        self.assertEqual(fd(rs,'screen','board')['affected_events'],2)

    def test_empty_joint_population_is_not_zero_ambiguity(self):
        empty=fd(decoded([event(screen=None)]),'board','screen')
        clean=fd(decoded([event()]),'board','screen')
        self.assertEqual(empty['eligible_events'],0);self.assertIsNone(empty['affected_share'])
        self.assertEqual(clean['affected_share'],0)

    def test_unknown_user_kept_globally_not_in_user_scope(self):
        rs=decoded([event(user=None),event()])
        self.assertEqual(fd(rs,'board','screen')['eligible_events'],2)
        self.assertEqual(fd(rs,'board','screen',True)['eligible_events'],1)

    def test_family_pools_do_not_mix_modes(self):
        rs=decoded([event(family='quickplay'),event(family='normal'),event(family='mode_unknown')])
        self.assertEqual([r['board'] for r in rs],['B',None,None])
        groups={f:[r for r in rs if r['family']==f] for f in ('normal','quickplay','mode_unknown')}
        self.assertTrue(all(len(v)==1 for v in groups.values()))

    def test_monthly_observed_reuse(self):
        rs=decoded([event(month='2018-06-01'),event(month='2018-07-01')])
        self.assertEqual(entity_summary(rs,'board')['multi_month_pairs'],1)

    def test_previous_observed_not_previous_calendar_month(self):
        rows=compare_observed_months({date(2018,6,1):{'A'},date(2018,8,1):{'A'}})
        self.assertEqual(rows[1],(date(2018,8,1),date(2018,6,1),0,0,True))
        self.assertEqual(rows[0][2:],(None,None,None))

    def test_exact_set_additions_and_removals(self):
        rows=compare_observed_months({date(2018,6,1):{'A','B'},date(2018,7,1):{'B','C'}})
        self.assertEqual(rows[1][2:4],(1,1))

    def test_identical_events_and_histograms_conserve_mass(self):
        rs=decoded([event()]*4+[event(board='C')])
        x=entity_summary(rs,'board');self.assertEqual(x['event_count'],5)
        self.assertEqual(sum(x['values_per_user_hist'].values()),1)
        self.assertEqual(sum(k*n for k,n in x['values_per_user_hist'].items()),x['user_value_pairs'])

    def test_public_user_histogram_contains_no_identifiers_or_history(self):
        x=entity_summary(decoded([event(),event(user='private-user-B')]),'screen')
        public={'values_per_user_hist':x['values_per_user_hist'],'user_value_pairs':x['user_value_pairs']}
        serialized=json.dumps(public)
        self.assertNotIn('private-user-A',serialized);self.assertNotIn('private-user-B',serialized)

    def test_sql_static_safety_and_output_boundary(self):
        sql=Path('sql/phase2/28_board_screen_identity.sql').read_text()
        self.assertIn("_TABLE_SUFFIX BETWEEN '20180612' AND '20181003'",sql)
        self.assertNotIn('event_timestamp',sql)
        output=sql.split('output AS (',1)[1]
        self.assertNotIn('user_key',output);self.assertNotIn('user_pseudo_id',output)
        self.assertNotIn('user_dependencies d',output)
        self.assertNotIn('COALESCE(screen_id',sql)


if __name__=='__main__':
    unittest.main()
