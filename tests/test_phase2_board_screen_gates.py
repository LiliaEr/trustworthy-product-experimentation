"""Offline synthetic counterexamples for SQL28A conditional lookup gates."""
import json
from copy import deepcopy
from pathlib import Path
import hashlib
import unittest
from scripts.validate_phase2_board_screen_gates import (
    bridge_gate, compare_source_metadata, exact_lookup_join, functional_dependency,
    normalize_raw_screen, population_gate, zero_gate,
)


def raw(tag, x):
    slots = dict(INT64='int_value', FLOAT='float_value', DOUBLE='double_value')
    data = dict(storage_type=tag, int_value=None, float_value=None, double_value=None)
    data[slots[tag]] = x
    return json.dumps(data)


def fd(pairs):
    return functional_dependency(pairs, source='synthetic pairs')


class GateTests(unittest.TestCase):
    def test_one_to_one(self):
        pairs = [('1', 'A'), ('2', 'B')]
        self.assertEqual(fd(pairs)['status'], 'PASS')
        self.assertEqual(fd([(b, a) for a, b in pairs])['status'], 'PASS')

    def test_many_to_one_forward_pass_reverse_fail(self):
        pairs = [('1', 'A'), ('2', 'A')]
        self.assertEqual(fd(pairs)['status'], 'PASS')
        self.assertEqual(fd([(b, a) for a, b in pairs])['status'], 'FAIL')

    def test_conflicting_mapping_fails(self):
        self.assertEqual(fd([('1', 'A'), ('1', 'B')])['status'], 'FAIL')

    def test_missing_counterpart_fails(self):
        self.assertEqual(fd([('1', None)])['status'], 'FAIL')
        with self.assertRaises(ValueError):
            exact_lookup_join([dict(screen='2')], [('1', 'A')])

    def test_empty_population_is_not_empirical_fd(self):
        self.assertEqual(fd([])['status'], 'NOT APPLICABLE')
        self.assertEqual(population_gate([0, 0], 0, source='fixture')['status'], 'NOT APPLICABLE')

    def test_global_fd_does_not_prove_population_equivalence(self):
        self.assertEqual(fd([('1', 'A')])['status'], 'PASS')
        self.assertEqual(population_gate([2, 1], 1, source='fixture')['status'], 'FAIL')

    def test_equal_nonempty_subset_counts(self):
        self.assertEqual(population_gate([3, 3], 3, source='fixture')['status'], 'PASS')

    def test_invalid_or_missing_counts_not_passing(self):
        for counts, joint in [([], 0), ([None, 1], 1), ([True, 1], 1), ([1], -1)]:
            with self.subTest(counts=counts):
                self.assertEqual(population_gate(counts, joint, source='fixture')['status'], 'NOT VERIFIED')
        self.assertEqual(population_gate([1, 1], 2, source='fixture')['status'], 'FAIL')

    def test_storage_gate_violation_and_unknown(self):
        self.assertEqual(zero_gate({'unexpected': 0, 'conflicts': 0}, 4, source='fixture')['status'], 'PASS')
        self.assertEqual(zero_gate({'unexpected': 1}, 4, source='fixture')['status'], 'FAIL')
        self.assertEqual(zero_gate({'unexpected': None}, 4, source='fixture')['status'], 'NOT VERIFIED')

    def test_benign_raw_normalized_collision(self):
        raws = [(raw('INT64', 7), 'A', 2), (raw('DOUBLE', 7.0), 'A', 3)]
        result = bridge_gate(raws, [('7', 'A', 5)], source='fixture')
        self.assertEqual(result['status'], 'PASS')
        self.assertEqual(len(result['actual']), 1)

    def test_raw_fd_can_pass_while_normalized_fd_fails(self):
        pairs = [(raw('INT64', 7), 'A'), (raw('DOUBLE', 7.0), 'B')]
        self.assertEqual(fd(pairs)['status'], 'PASS')
        self.assertEqual(fd([(normalize_raw_screen(s), p) for s, p in pairs])['status'], 'FAIL')

    def test_bridge_preserves_mass_and_detects_loss(self):
        rows = [(raw('INT64', 7), 'A', 4)]
        result = bridge_gate(rows, [('7', 'A', 3)], source='fixture')
        self.assertEqual(result['status'], 'FAIL')
        self.assertTrue(all(k in result for k in ['expected', 'actual', 'status', 'source']))

    def test_int64_max_string_and_no_float_rounding(self):
        self.assertEqual(normalize_raw_screen(raw('INT64', str(2**63-1))), str(2**63-1))
        self.assertEqual(normalize_raw_screen(raw('DOUBLE', -0.0)), '0')

    def test_invalid_raw_values_rejected(self):
        for s in [raw('DOUBLE', 1.5), raw('DOUBLE', 2**53), raw('DOUBLE', float('nan')),
                  raw('INT64', str(2**63)), raw('INT64', True)]:
            with self.subTest(raw=s), self.assertRaises(ValueError): normalize_raw_screen(s)
        data = json.loads(raw('INT64', 1)); data['double_value'] = 1.0
        with self.assertRaises(ValueError): normalize_raw_screen(json.dumps(data))

    def test_join_duplicate_lookup_rows_multiply_and_are_rejected(self):
        events = [dict(screen='1'), dict(screen='1')]
        lookup = [('1', 'A'), ('1', 'A')]
        naive = [(e, v) for e in events for k, v in lookup if e['screen'] == k]
        self.assertEqual(len(naive), 4)
        with self.assertRaises(ValueError): exact_lookup_join(events, lookup)

    def test_join_retains_repeated_emissions_and_many_to_one(self):
        events = [dict(screen=s, user='private', month=m) for s, m in
                  [('1', 'June'), ('1', 'June'), ('2', 'August')]]
        out = exact_lookup_join(events, [('1', 'A'), ('2', 'A')])
        self.assertEqual(len(out), 3)
        self.assertEqual(len({(e['user'], e['counterpart']) for e in out}), 1)
        self.assertEqual([e['month'] for e in out], ['June', 'June', 'August'])
        self.assertEqual(events[0], {k: v for k, v in out[0].items() if k != 'counterpart'})

    def test_family_context_must_be_in_lookup_key(self):
        events = [dict(screen=('normal', '7')), dict(screen=('quickplay', '7'))]
        out = exact_lookup_join(events, [(('normal', '7'), 'N'), (('quickplay', '7'), 'Q')])
        self.assertEqual([e['counterpart'] for e in out], ['N', 'Q'])

    def test_metadata_match_is_not_snapshot_proof(self):
        m = {'table': dict(id='x', etag='e', lastModifiedTime='1', schema=[], type='TABLE',
                           location='US', numRows='3', numBytes='100', creationTime='0')}
        self.assertEqual(compare_source_metadata(m, deepcopy(m), source='fixture')['status'], 'NOT VERIFIED')
        changed = deepcopy(m); changed['table']['etag'] = 'new'
        self.assertEqual(compare_source_metadata(m, changed, source='fixture')['status'], 'FAIL')
        self.assertEqual(compare_source_metadata(m, {}, source='fixture')['status'], 'NOT VERIFIED')

    def test_new_source_table_or_source_version_fails(self):
        m = {'table': dict(id='x', etag='e', lastModifiedTime='1', schema=[], type='TABLE',
                           location='US', numRows='3', numBytes='100', creationTime='0')}
        changed = deepcopy(m); changed['new_table'] = deepcopy(changed['table'])
        self.assertEqual(compare_source_metadata(m, changed, source='fixture')['status'], 'FAIL')
        changed = deepcopy(m); changed['table']['lastModifiedTime'] = '2'
        self.assertEqual(compare_source_metadata(m, changed, source='fixture')['status'], 'FAIL')

    def test_unchanged_sql28a_receipt_fingerprint(self):
        path = Path('sql/phase2/28a_board_screen_identity.sql')
        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),
                         '77c8fcb1bc444b53777e1a4675cf991ad42090850b1608642f9fcfbdd1c94767')


if __name__ == '__main__':
    unittest.main()
