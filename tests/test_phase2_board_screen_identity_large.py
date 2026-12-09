"""Bounded-memory production validator exercised on full synthetic contracts."""
import csv
import gzip
import json
from pathlib import Path
import tempfile
import unittest
from scripts.merge_phase2_board_screen_modules import COLUMNS
from scripts.validate_phase2_board_screen_identity_large import run
from scripts.validate_phase2_level_identity import decode_evidence
from test_phase2_board_screen_identity_validator import fixture, fixture_files, assert_provenance


class LargeValidatorTests(unittest.TestCase):
    def run_fixture(self, mutate=None):
        rows,c,b,i=fixture()
        if mutate:mutate(rows)
        with tempfile.TemporaryDirectory() as d:
            path,c,baseline_path,inventory_path=fixture_files(d,rows)
            registry=Path(d)/'registry.gz'
            result=run(path,registry,db_path=str(Path(d)/'work.duckdb'),catalog=c,
                       baseline_path=baseline_path,inventory_path=inventory_path)
            assert_provenance(self,result,[path,baseline_path,inventory_path])
            with gzip.open(registry,'rt') as h:self.assertEqual(decode_evidence(json.load(h)),result)
            return result

    def test_missing_provenance_fails_before_database_creation(self):
        with tempfile.TemporaryDirectory() as d:
            path,c,b,i=fixture_files(d)
            db=Path(d)/'work.duckdb'
            with self.assertRaises(FileNotFoundError):
                run(path,Path(d)/'registry.gz',db_path=str(db),catalog=c,
                    baseline_path=b,inventory_path=Path(d)/'missing.csv')
            self.assertFalse(db.exists())
            self.assertFalse((Path(d)/'registry.gz').exists())

    def test_wrong_column_schema_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            path,c,b,i=fixture_files(d)
            path.write_text(path.read_text().replace('metrics_json','wrong_column',1))
            with self.assertRaisesRegex(ValueError,'Column schema/order'):
                run(path,Path(d)/'registry.gz',db_path=str(Path(d)/'work.duckdb'),
                    catalog=c,baseline_path=b,inventory_path=i)

    def test_strict_population_failure_is_not_joint_only_failure(self):
        from scripts.validate_phase2_board_screen_identity_large import relation_eligibility_checks
        from scripts.validate_phase2_board_screen_gates import population_gate
        coverage=[dict(context=('quickplay','family','__QUICKPLAY__','all_period',None),
                       counts=dict(screen_id_valid_events=2,screen_class_valid_events=3,
                                   screen_class_joint_valid_events=2,board_valid_events=4,
                                   board_screen_joint_valid_events=2))]
        self.assertEqual(population_gate([2,3],2,source='synthetic')['status'],'FAIL')
        self.assertEqual([x['status'] for x in relation_eligibility_checks(coverage)],['PASS','PASS'])
        # A mapping/lookup/source proof is still required separately.

    def test_complete_contract_and_registry(self):
        r=self.run_fixture()
        self.assertTrue(r['technical_pass'],[x for x in r['checks'] if x['kind']=='technical' and x['status']=='FAIL'])
        self.assertEqual(r['checksum_before'],r['checksum_after'])
        self.assertEqual(r['status_counts']['empirical']['NOT VERIFIED'],2)

    def test_duplicate_row_rejected(self):
        with self.assertRaises(AssertionError):self.run_fixture(lambda rows:rows.append(dict(rows[0])))

    def test_pair_mass_change_rejected(self):
        def mutate(rows):
            row=next(x for x in rows if x['row_type']=='relation_pair')
            data=json.loads(row['metrics_json']);data['event_count']=3;row['metrics_json']=json.dumps(data)
        r=self.run_fixture(mutate)
        self.assertFalse(r['technical_pass'])
        self.assertTrue(any(x['name']=='Exact full-history/monthly dependency rows' and x['status']=='FAIL' for x in r['checks']))

    def test_temporal_change_rejected(self):
        def mutate(rows):
            row=next(x for x in rows if x['row_type']=='global_temporal')
            data=json.loads(row['metrics_json']);data['added_counterparts']=0;row['metrics_json']=json.dumps(data)
        r=self.run_fixture(mutate)
        self.assertFalse(r['technical_pass'])
        self.assertTrue(any(x['name']=='G13 exact temporal sets/previous-observed/gaps' and x['status']=='FAIL' for x in r['checks']))


if __name__=='__main__':unittest.main()
