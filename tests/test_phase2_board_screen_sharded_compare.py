import json
import unittest
from scripts.resume_phase2_board_screen_sharded import bounded_compare
from scripts.prototype_phase2_board_screen_canonical import canonicalize,reconstruct
from test_phase2_board_screen_canonical import original_fixture


class BoundedCompareTests(unittest.TestCase):
    def test_exact_bucketed_comparison(self):
        c=original_fixture();canonicalize(c);reconstruct(c)
        self.assertEqual(bounded_compare(c,'original','reconstructed',semantic=True)['mismatches'],0);c.close()

    def test_duplicate_keys_cannot_escape_partition(self):
        c=original_fixture();canonicalize(c);reconstruct(c)
        c.execute('INSERT INTO reconstructed SELECT * FROM reconstructed LIMIT 1')
        with self.assertRaisesRegex(AssertionError,'Duplicate'):bounded_compare(c,'original','reconstructed',semantic=True)
        c.close()

    def test_missing_and_changed_records_fail(self):
        c=original_fixture();canonicalize(c);reconstruct(c)
        c.execute("UPDATE reconstructed SET metrics_json=json_merge_patch(metrics_json,'{\"event_count\":999}') WHERE row_type='global_dependency'")
        with self.assertRaises(AssertionError):bounded_compare(c,'original','reconstructed',semantic=True)
        c.close()

    def test_null_and_boolean_type_checks_preserved(self):
        c=original_fixture();canonicalize(c);reconstruct(c)
        c.execute("UPDATE reconstructed SET metrics_json=json_merge_patch(metrics_json,'{\"observed_set_changed\":0}') WHERE row_type='global_temporal'")
        with self.assertRaises(AssertionError):bounded_compare(c,'original','reconstructed',semantic=True)
        c.close()
