"""Pure in-memory canonical reconstruction/negative regression cases."""
import json
import unittest
import duckdb
from scripts.merge_phase2_board_screen_modules import COLUMNS
from scripts.prototype_phase2_board_screen_canonical import (
    SQLTYPES,canonicalize,reconstruct,compare,validate_canonical,
)
from test_phase2_board_screen_identity_validator import fixture


def original_fixture():
    con=duckdb.connect()
    con.execute('CREATE TABLE original('+','.join(c+' '+t for c,t in zip(COLUMNS,SQLTYPES))+')')
    rows=fixture()[0]
    con.executemany('INSERT INTO original VALUES ('+','.join(['?']*len(COLUMNS))+')',[[r[c] for c in COLUMNS] for r in rows])
    return con


def raw(tag,x):
    return json.dumps(dict(storage_type=tag,int_value=x if tag=='INT64' else None,
                          float_value=None,double_value=x if tag=='DOUBLE' else None))


def custom(contexts,facts):
    c=duckdb.connect()
    c.execute('CREATE TABLE contexts(context_id BIGINT,family VARCHAR,scope VARCHAR,event_name VARCHAR,period_kind VARCHAR,reported_month DATE)')
    c.executemany('INSERT INTO contexts VALUES (?,?,?,?,?,?)',[(i,'quickplay','event','level_start_quickplay',p,m) for i,p,m in contexts])
    c.execute('CREATE TABLE metadata('+','.join(k+' '+t for k,t in zip(COLUMNS,SQLTYPES))+')')
    c.execute('CREATE TABLE pair_facts(context_id BIGINT,representation VARCHAR,relation VARCHAR,left_key VARCHAR,right_key VARCHAR,event_count BIGINT,reported_dates BIGINT)')
    c.executemany('INSERT INTO pair_facts VALUES (?,?,?,?,?,?,?)',facts)
    return c


class CanonicalTests(unittest.TestCase):
    def test_same_sample_four_format_roundtrips(self):
        import uuid
        from pathlib import Path
        from scripts.prototype_phase2_board_screen_canonical import measure_formats
        # New tiny private fixtures are retained; no existing file is removed.
        target=Path('/tmp/sql28a_canonical_format_test_'+uuid.uuid4().hex)
        target.mkdir(mode=0o700)
        c=original_fixture();out=measure_formats(c,target)
        self.assertEqual(set(out['format_bytes']),{'CSV','gzip','ZSTD','SNAPPY'})
        self.assertEqual(out['checks']['CSV']['mismatches'],0) if 'CSV' in out['checks'] else self.assertEqual(out['checks']['csv']['mismatches'],0)
        self.assertEqual(out['checks']['gzip']['byte_roundtrip'],'PASS')
        for codec in ['ZSTD','SNAPPY']:self.assertEqual(out['checks'][codec]['mismatches'],0)
        c.close()

    def test_complete_source_fixture_exact_reconstruction(self):
        c=original_fixture();canonicalize(c);reconstruct(c)
        self.assertEqual(compare(c,'original','reconstructed',semantic=True)['mismatches'],0)
        self.assertEqual(c.execute("SELECT count(*) FROM reconstructed WHERE row_type='coverage' AND reported_month IS NULL").fetchone()[0],2)
        c.close()

    def test_source_duplicates_rejected_not_deduplicated(self):
        c=original_fixture();c.execute('INSERT INTO original SELECT * FROM original LIMIT 1')
        with self.assertRaisesRegex(AssertionError,'Duplicate'):canonicalize(c)
        c.close()

    def test_canonical_pair_duplicates_rejected(self):
        c=original_fixture();canonicalize(c);c.execute('INSERT INTO pair_facts SELECT * FROM pair_facts LIMIT 1')
        with self.assertRaisesRegex(AssertionError,'Duplicate'):reconstruct(c)
        c.close()

    def test_duplicate_context_join_multiplication_rejected(self):
        c=original_fixture();canonicalize(c);c.execute('INSERT INTO contexts SELECT * FROM contexts LIMIT 1')
        with self.assertRaisesRegex(AssertionError,'Duplicate'):reconstruct(c)
        c.close()

    def test_missing_context_and_counterpart_rejected(self):
        for assignment in ['context_id=999999','right_key=NULL','left_key=NULL']:
            with self.subTest(assignment=assignment):
                c=original_fixture();canonicalize(c);c.execute('UPDATE pair_facts SET '+assignment)
                with self.assertRaises(AssertionError):reconstruct(c)
                c.close()

    def test_raw_normalized_collision_does_not_sum_distinct_dates(self):
        intkey,doublekey=raw('INT64',7),raw('DOUBLE',7.0)
        c=custom([(1,'all_period',None)],[(1,'raw','screen_class',intkey,'Game',2,1),
              (1,'raw','screen_class',doublekey,'Game',3,1),(1,'normalized','screen_class','7','Game',5,1)])
        reconstruct(c)
        row=c.execute("SELECT metrics_json FROM reconstructed WHERE row_type='relation_pair' AND representation='normalized'").fetchone()[0]
        self.assertEqual(json.loads(row),dict(event_count=5,reported_dates=1,rights_per_left=1,lefts_per_right=1))
        self.assertEqual(c.execute("SELECT count(*) FROM reconstructed WHERE row_type='relation_pair' AND representation='raw'").fetchone()[0],2)
        self.assertEqual(c.execute("SELECT json_extract_string(metrics_json,'$.distinct_left') FROM reconstructed WHERE row_type='relation_summary' AND representation='raw'").fetchone()[0],'2')
        c.close()

    def test_family_reported_dates_are_preserved_not_summed_across_events(self):
        c=original_fixture();canonicalize(c);reconstruct(c)
        # Two different scopes each retain their own exact date metric.
        rows=c.execute("SELECT scope,json_extract_string(metrics_json,'$.reported_dates') FROM reconstructed WHERE row_type='relation_pair' AND representation='normalized' AND entity_kind='screen_class' AND period_kind='all_period' ORDER BY scope").fetchall()
        self.assertEqual(rows,[('event','1'),('family','1')]);c.close()

    def test_temporal_gap_and_first_observation_nulls(self):
        key=raw('INT64',7)
        c=custom([(1,'all_period',None),(2,'month','2018-06-01'),(3,'month','2018-08-01')],
                 [(1,'raw','screen_class',key,'A',2,1),(1,'raw','screen_class',key,'B',3,1),
                  (2,'raw','screen_class',key,'A',2,1),(3,'raw','screen_class',key,'B',3,1)])
        reconstruct(c)
        rs=c.execute("SELECT metrics_json FROM reconstructed WHERE row_type='global_temporal' AND direction='left_to_right' ORDER BY reported_month").fetchall()
        june,aug=[json.loads(r[0]) for r in rs]
        self.assertIsNone(june['previous_observed_month']);self.assertIsNone(june['added_counterparts'])
        self.assertIsNone(june['observed_set_changed'])
        self.assertEqual(aug['previous_observed_month'],'2018-06-01')
        self.assertEqual((aug['added_counterparts'],aug['removed_counterparts']),(1,1))
        self.assertIs(aug['unobserved_month_gap'],True);self.assertIs(aug['observed_set_changed'],True)
        self.assertEqual(c.execute("SELECT count(*) FROM reconstructed WHERE reported_month=DATE '2018-07-01'").fetchone()[0],0)
        c.close()

    def test_wide_signed_int64_raw_keys_are_exact_strings(self):
        for x in [str(2**63-1),str(-(2**63))]:
            c=custom([(1,'all_period',None)],[(1,'raw','screen_class',raw('INT64',x),'Game',1,1),
                                            (1,'normalized','screen_class',x,'Game',1,1)])
            reconstruct(c)
            keys={r[0] for r in c.execute("SELECT entity_key FROM reconstructed WHERE row_type='relation_pair'").fetchall()}
            self.assertEqual(keys,{raw('INT64',x),x});c.close()

    def test_metadata_numeric_representation_and_null_are_exact(self):
        c=original_fixture()
        c.execute("UPDATE original SET metrics_json=json_merge_patch(metrics_json,'{\"exact_int_min\":\"-9223372036854775808\",\"exact_int_max\":\"9223372036854775807\"}') WHERE row_type='numeric_quality'")
        canonicalize(c);reconstruct(c)
        self.assertEqual(compare(c,'original','reconstructed',semantic=True)['mismatches'],0);c.close()

    def test_null_not_zero_and_boolean_not_numeric(self):
        for patch in ['{"added_counterparts":0}','{"observed_set_changed":0}']:
            c=original_fixture();canonicalize(c);reconstruct(c)
            c.execute("UPDATE reconstructed SET metrics_json=json_merge_patch(metrics_json,?) WHERE row_type='global_temporal'",[patch])
            with self.assertRaisesRegex(AssertionError,'mismatch'):compare(c,'original','reconstructed',semantic=True)
            c.close()

    def test_lost_temporal_history_or_counterpart_fails_comparison(self):
        c=original_fixture();canonicalize(c)
        c.execute("UPDATE pair_facts SET right_key='Different' WHERE relation='screen_class'")
        reconstruct(c)
        with self.assertRaisesRegex(AssertionError,'mismatch'):compare(c,'original','reconstructed',semantic=True)
        c.close()


if __name__=='__main__':unittest.main()
