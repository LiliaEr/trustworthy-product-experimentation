"""Offline exactness/contract tests for SQL28 redesign, no real source calls."""
import json
import re
import unittest
from pathlib import Path
from scripts.merge_phase2_board_screen_modules import COLUMNS,D_PATHS,deep_merge,expected_modules,merge_rows


def row(kind='coverage', entity='not_applicable', metrics=None, **changes):
    r=dict(zip(COLUMNS,['coverage','quickplay','event','level_start_quickplay','all_period',None,
                       'not_applicable','not_applicable',None,None,None,None,'{}']))
    r.update(row_type=kind,entity_kind=entity,metrics_json=json.dumps(metrics or {}));r.update(changes)
    return r


class ContractTests(unittest.TestCase):
    def test_exact_coverage_merge_no_sum_or_zero_fill(self):
        a=row(metrics={'counts':{'total_events':4,'board_valid_events':3},'board_valid_events_coverage':.75})
        d=row(metrics={'counts':{'identified_users':2,'invalid_user_events':1}})
        out=merge_rows({'A':[a],'D':[d]})
        self.assertEqual(len(out),1)
        self.assertEqual(json.loads(out[0]['metrics_json']),{'counts':{'total_events':4,'board_valid_events':3,'identified_users':2,'invalid_user_events':1},'board_valid_events_coverage':.75})

    def test_all_thirteen_row_types_have_complete_ownership(self):
        kinds={'coverage','presence','parameter_quality','numeric_quality','entity_value','entity_summary',
               'user_entity_hist','relation_pair','relation_summary','global_dependency','user_dependency_hist',
               'global_temporal','user_temporal_hist'}
        self.assertEqual(len(kinds),13)
        for kind in kinds:
            self.assertTrue(expected_modules(row(kind,entity='board' if kind in {'entity_value','entity_summary','user_entity_hist'} else 'not_applicable')))

    def test_every_shared_field_split_restores_original(self):
        for kind, paths in D_PATHS.items():
            d={}
            for path in paths:
                if len(path)==2:d.setdefault(path[0],{})[path[1]]=2
                else:d[path[0]]=2
            a={'counts':{'total_events':10}} if kind=='coverage' else {'event_count':10}
            actual=merge_rows({'A':[row(kind,metrics=a)],'D':[row(kind,metrics=d)]})
            self.assertEqual(json.loads(actual[0]['metrics_json']),deep_merge(a,d))

    def test_missing_D_is_rejected(self):
        with self.assertRaises(ValueError):merge_rows({'A':[row(metrics={'counts':{'total_events':2}})]})

    def test_missing_A_is_rejected(self):
        with self.assertRaises(ValueError):merge_rows({'D':[row(metrics={'counts':{'identified_users':2,'invalid_user_events':0}})]})

    def test_A_cannot_fake_deferred_zero(self):
        with self.assertRaises(ValueError):merge_rows({'A':[row(metrics={'counts':{'total_events':2,'identified_users':0}})]})

    def test_D_cannot_omit_a_field_or_add_fake_fields(self):
        for metrics in [{'counts':{'identified_users':1}}, {'counts':{'identified_users':1,'invalid_user_events':0,'total_events':2}}]:
            with self.subTest(metrics=metrics), self.assertRaises(ValueError):merge_rows({'D':[row(metrics=metrics)]})

    def test_entity_partitions_are_disjoint(self):
        b=row('entity_value','board',{'event_count':4},entity_key='B')
        c=row('entity_value','screen_id',{'event_count':4},entity_key='1')
        result=merge_rows({'B':[b],'C':[c]})
        self.assertEqual(len(result),2)
        with self.assertRaises(ValueError):merge_rows({'B':[c]})

    def test_months_and_families_never_sum_into_all_period(self):
        rs=[row('presence',metrics={'event_count':1},family=f,reported_month=m,period_kind='month')
            for f,m in [('normal','2018-06-01'),('normal','2018-07-01'),('quickplay','2018-06-01')]]
        self.assertEqual(len(merge_rows({'A':rs})),3)

    def test_monthly_distinct_sum_is_not_full_history(self):
        june={'u','v'};july={'v','w'}
        self.assertNotEqual(len(june)+len(july),len(june|july))
        self.assertEqual(len(june|july),3)

    def test_conflicting_metrics_rejected_including_type_changes(self):
        with self.assertRaises(ValueError):deep_merge({'events':1},{'events':2})
        with self.assertRaises(ValueError):deep_merge({'events':1},{'events':1.0})

    def test_null_is_not_zero_or_missing(self):
        self.assertEqual(deep_merge({'ratio':None},{'events':0}),{'ratio':None,'events':0})
        with self.assertRaises(ValueError):deep_merge({'ratio':None},{'ratio':0})

    def test_duplicate_keys_not_silently_deduplicated(self):
        x=row('presence',metrics={'event_count':1})
        with self.assertRaises(ValueError):merge_rows({'A':[x,x]})

    def test_public_privacy_guard(self):
        with self.assertRaises(ValueError):merge_rows({'B':[row('entity_value','board',{'nested':{'user_key':'private'}})]})

    def test_original_sql_is_immutable_and_candidate_uses_all_slots(self):
        original=Path('sql/phase2/28_board_screen_identity.sql').read_text()
        candidate=Path('sql/phase2/28_board_screen_identity_optimized.sql').read_text()
        for slot in ['string_value','int_value','float_value','double_value']:
            self.assertIn('p.value.'+slot+' AS '+slot,candidate)
        self.assertNotIn('p.value.*',candidate)
        # Every downstream CTE is textually identical; only equivalent extraction moves upstream.
        for name in ['inspected','technical','normalized','parameter_inspection','output']:
            pattern=rf'(?ms)^{name} AS \(\n(.*?)(?=\n\),\n|\n\)\nSELECT \* FROM output)'
            self.assertEqual(re.search(pattern,original).group(1),re.search(pattern,candidate).group(1))

    def test_modules_preserve_validation_and_history(self):
        for letter in 'abcd':
            sql=Path(f'sql/phase2/28{letter}_board_screen_identity.sql').read_text()
            self.assertIn("_TABLE_SUFFIX BETWEEN '20180612' AND '20181003'",sql)
            self.assertIn('ABS(screen_id_v.double_value)<=9007199254740991',sql)
            self.assertIn('board_records=1',sql)
            output=sql.split('output AS (',1)[1]
            self.assertNotIn('user_key',output);self.assertNotIn('user_pseudo_id',output)
        a=Path('sql/phase2/28a_board_screen_identity.sql').read_text()
        self.assertNotIn('user_pseudo_id',a)
        self.assertNotIn('identified_users',a)
        self.assertIn('e.user_pseudo_id',Path('sql/phase2/28d_board_screen_identity.sql').read_text())

    def test_exact_user_joint_diagnostics_are_retained_in_D(self):
        d=Path('sql/phase2/28d_board_screen_identity.sql').read_text()
        for name in ['user_dependencies','user_sets','user_differences','user_temporal_hist']:
            self.assertIn(name+' AS (',d)
        self.assertNotIn('APPROX_',d)
        self.assertIn('prev.counterpart=cur.counterpart',d)


if __name__=='__main__':unittest.main()
