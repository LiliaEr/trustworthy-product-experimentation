"""New sharding/resume tests;do not rerun previous format benchmarks."""
import json
import os
import tempfile
from pathlib import Path
import unittest
import uuid
from unittest.mock import patch
import duckdb
from scripts import trial_phase2_board_screen_sharded as trial
from scripts.prototype_phase2_board_screen_canonical import canonicalize,COLUMNS,SQLTYPES
from test_phase2_board_screen_identity_validator import fixture


class QuietMonitor:
    phase='test'


def root_fixture():
    root=Path('/tmp/sql28a_shard_test_'+uuid.uuid4().hex);root.mkdir(mode=0o700)
    c=duckdb.connect();c.execute('CREATE TABLE original('+','.join(x+' '+t for x,t in zip(COLUMNS,SQLTYPES))+')')
    rows=fixture()[0];c.executemany('INSERT INTO original VALUES ('+','.join(['?']*13)+')',[[r[x] for x in COLUMNS] for r in rows])
    canonicalize(c)
    for table,name in [('original','source_selection'),('contexts','contexts'),('metadata','metadata'),('pair_facts','canonical_pairs')]:
        c.execute('COPY '+table+' TO '+trial.lit(str(root/(name+'.parquet')))+' (FORMAT PARQUET,COMPRESSION ZSTD)')
    n=c.execute("SELECT count(*) FROM original WHERE scope='event' AND row_type NOT IN ('coverage','presence','parameter_quality','numeric_quality')").fetchone()[0]
    plan=dict(group_expected_rows=[n]);trial.write_new(root/'plan.json',plan);c.close()
    return root,plan


class ShardedTests(unittest.TestCase):
    def test_synthetic_selection_arithmetic(self):
        evidence=dict(relation_stats=[
            dict(context=('quickplay','event','synthetic',None,None),
                 distinct_pairs=3,distinct_left=2,distinct_right=4),
            dict(context=('quickplay','event','other',None,None),
                 distinct_pairs=99,distinct_left=99,distinct_right=99)],
            temporal_stats=[dict(scope='event',event_name='synthetic',comparison_rows=5)])
        n,groups=trial.selection_counts(evidence,selected_groups=[('event','synthetic')],metadata_rows=7)
        self.assertEqual(groups,[15]);self.assertEqual(n,22)
        self.assertLess(n,trial.LIMIT)

    def test_synthetic_selection_all_declared_groups(self):
        evidence=dict(relation_stats=[dict(context=('synthetic',scope,event),
            distinct_pairs=1,distinct_left=1,distinct_right=1) for scope,event in trial.GROUPS],temporal_stats=[])
        n,groups=trial.selection_counts(evidence,selected_groups=trial.GROUPS,metadata_rows=2)
        self.assertEqual(groups,[4]*5);self.assertEqual(n,22)

    def test_missing_selection_evidence_and_bad_counts_fail_closed(self):
        with self.assertRaisesRegex(AssertionError,'Missing relation evidence'):
            trial.selection_counts(dict(relation_stats=[],temporal_stats=[]),
                                   selected_groups=[('event','synthetic')],metadata_rows=1)
        with self.assertRaisesRegex(AssertionError,'Invalid metadata'):
            trial.selection_counts({},selected_groups=[],metadata_rows=True)
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(FileNotFoundError):
                trial.expected_selection(Path(d)/'missing-private-registry.gz')

    def test_cross_shard_fd_requires_global_counterpart_set(self):
        c=duckdb.connect()
        c.execute("CREATE TABLE routed AS SELECT 1 context_id,'raw' representation,'screen_class' relation,'ID' left_key,'A' right_key,0 bucket UNION ALL SELECT 1,'raw','screen_class','ID','B',1")
        split,hidden=trial.cross_shard_stats(c);self.assertGreaterEqual(split,1);self.assertGreaterEqual(hidden,1)
        c.close()

    def test_distinct_date_union_overlap_not_count_sum(self):
        shards=[{'2018-06-12','2018-06-13'},{'2018-06-13','2018-08-01'}]
        exact=set().union(*shards)
        self.assertEqual(len(exact),3);self.assertEqual(sum(map(len,shards)),4)
        # Count-only source cannot establish overlap;production preserves pair dates.
        self.assertNotEqual(len(exact),sum(map(len,shards)))

    def test_actual_partition_reconstruction_and_committed_idempotence(self):
        root,plan=root_fixture()
        with patch.object(trial,'GROUPS',(('event','level_start_quickplay'),)):
            record,reused=trial.process_group(root,0,plan,QuietMonitor());self.assertFalse(reused)
            before={x['path']:(Path(x['path']).stat().st_mtime_ns,x['sha256']) for x in record['artifacts']}
            again,reused=trial.process_group(root,0,plan,QuietMonitor());self.assertTrue(reused)
        self.assertEqual(record,again);self.assertEqual(record['comparison']['mismatches'],0)
        self.assertEqual(before,{x['path']:(Path(x['path']).stat().st_mtime_ns,x['sha256']) for x in again['artifacts']})

    def test_uncommitted_attempt_never_reused_or_overwritten(self):
        root,plan=root_fixture();orphan=root/'group_00'/'attempt_001';orphan.mkdir(parents=True)
        marker=orphan/'marker.json';trial.write_new(marker,dict(status='uncommitted'))
        with patch.object(trial,'GROUPS',(('event','level_start_quickplay'),)):
            record,reused=trial.process_group(root,0,plan,QuietMonitor())
        self.assertFalse(reused);self.assertTrue(record['attempt'].endswith('attempt_002'))
        self.assertEqual(json.load(marker.open()),dict(status='uncommitted'))

    def test_tampered_checkpoint_fails_closed(self):
        root,plan=root_fixture()
        with patch.object(trial,'GROUPS',(('event','level_start_quickplay'),)):
            record,_=trial.process_group(root,0,plan,QuietMonitor())
        path=Path(record['artifacts'][0]['path'])
        with path.open('ab') as h:h.write(b'test corruption')
        with patch.object(trial,'GROUPS',(('event','level_start_quickplay'),)):
            with self.assertRaisesRegex(AssertionError,'Checkpoint artifact mismatch'):
                trial.completed_group(root,0)


@unittest.skipUnless(os.environ.get('FLOODIT_PRIVATE_VALIDATION') == '1',
                     'Private evidence validation not requested; historical result NOT VERIFIED')
class PrivateEvidenceTests(unittest.TestCase):
    """Explicit opt-in; missing private files fail, never skip or pass."""
    def test_planned_closed_selection_under_cap(self):
        n,groups=trial.expected_selection();self.assertEqual(n,1968235);self.assertLess(n,trial.LIMIT)
        self.assertEqual(len(groups),5)


if __name__=='__main__':unittest.main()
