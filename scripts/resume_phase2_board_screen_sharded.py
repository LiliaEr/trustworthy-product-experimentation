"""Explicit validation revision after measured512MiB comparison OOM.

No change to source/selection/reconstruction/sharding/committed artifacts.
Partition only exact OUTPUT-key comparison;duplicates route to the same bucket.
"""
import argparse
import json
from pathlib import Path
from scripts import trial_phase2_board_screen_sharded as trial
from scripts import prototype_phase2_board_screen_canonical as proto

PARTS=16


def bounded_compare(c,left,right,*,semantic=False):
    # Release reconstructable engine work tables,never source files/canonical data.
    for name in ['edges','deps','degrees','summaries','temporal_base','adds','removes','temporal']:
        c.execute('DROP TABLE IF EXISTS '+name)
    c.execute('SET preserve_insertion_order=false')
    cols=','.join(proto.COLUMNS[:-1]);total=0
    for part in range(PARTS):
        predicate=f'cast(\'0x\'||substr(sha256(to_json(struct_pack('+','.join(x+':='+x for x in proto.COLUMNS[:-1])+f'))),1,8) AS UBIGINT)%{PARTS}={part}'
        c.execute('CREATE OR REPLACE TEMP VIEW comparison_left AS SELECT * FROM '+left+' WHERE '+predicate)
        c.execute('CREATE OR REPLACE TEMP VIEW comparison_right AS SELECT * FROM '+right+' WHERE '+predicate)
        out=proto.compare(c,'comparison_left','comparison_right',semantic=semantic)
        total+=out['rows']
    count=proto.scalar(c,'SELECT count(*) FROM '+left)
    proto.require(total==count,'Comparison bucket mass mismatch')
    return dict(rows=total,mismatches=0,schema_types='PASS',keys='PASS',null_semantics='PASS',values='PASS',comparison_buckets=PARTS)


def execute(root='/tmp/sql28a_sharded_trial_v1',stop_after=None,simulate_incomplete=False):
    root=Path(root);plan=root/'plan.json'
    proto.require(plan.exists(),'Resume only;original frozen plan required')
    revision=root/'VALIDATION_REVISION_002.json'
    policy=dict(version='output-key-comparison.v2',reason='Observed unpartitioned compare OOM at512MiB;no data mismatch',
                plan_sha256=trial.digest(plan),implementation_sha256=trial.digest(__file__),comparison_buckets=PARTS,
                preserved='source,selection,canonical/reconstruction schemas,logical/physical sharding,exact value/type checks',
                engine_work_release='drop only transient reconstructable DuckDB tables after reconstruction;no artifact deletion')
    if revision.exists():proto.require(json.load(revision.open())==policy,'Validation policy changed')
    else:trial.write_new(revision,policy)
    before=set(root.glob('run_*.json'))
    trial.compare=bounded_compare
    result=trial.execute(str(root),stop_after,simulate_incomplete)
    after=set(root.glob('run_*.json'));new=after-before
    proto.require(len(new)==1,'Expected one new resource receipt')
    run=next(iter(new))
    n=len(list(root.glob('validation_v2_invocation_*.json')))+1
    trial.write_new(root/f'validation_v2_invocation_{n:03}.json',dict(validation_revision_sha256=trial.digest(revision),run_receipt=str(run),run_sha256=trial.digest(run)))
    return result


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--root',default='/tmp/sql28a_sharded_trial_v1');p.add_argument('--stop-after',type=int);p.add_argument('--simulate-incomplete',action='store_true')
    a=p.parse_args();execute(a.root,a.stop_after,a.simulate_incomplete)
