"""Bounded sharded trial on local SQL28A aggregates. No cloud/network client.

Immutable plans,attempt directories and per-group COMMITTED receipts. Resume
checks hashes and reuses committed data;uncommitted attempts are never inputs.
"""
import argparse
import gzip
import hashlib
import json
import os
import resource
import shutil
import sys
import threading
import time
from datetime import datetime,timezone
from pathlib import Path
import duckdb
import psutil
from scripts.prototype_phase2_board_screen_canonical import (
    META,DERIVED,COLUMNS,SQLTYPES,CONTEXT,EXPECTED_SHA,lit,require,scalar,
    canonicalize,reconstruct,compare,
)
from scripts.validate_phase2_board_screen_identity_large import digest
from scripts.validate_phase2_level_identity import decode_evidence

GROUPS=(('family','__NORMAL__'),('event','level_complete_quickplay'),
        ('event','level_retry_quickplay'),('event','level_reset_quickplay'),('event','post_score'))
LIMIT=2000000
BUCKETS=4
ROUTING="cast('0x'||substr(sha256(to_json(struct_pack(family:=c.family,scope:=c.scope,event_name:=c.event_name,period_kind:=c.period_kind,reported_month:=c.reported_month,representation:=p.representation,relation:=p.relation,left_key:=p.left_key,right_key:=p.right_key))),1,8) AS UBIGINT)%4"


def utc():return datetime.now(timezone.utc).isoformat()


def write_new(path,value):
    with Path(path).open('x') as h:json.dump(value,h,indent=2);h.write('\n');h.flush();os.fsync(h.fileno())


def artifact(path,rows=None):
    result=dict(path=str(path),bytes=Path(path).stat().st_size,sha256=digest(path))
    if rows is not None:result['rows']=rows
    return result


def verify_artifacts(items):
    for item in items:
        p=Path(item['path'])
        require(p.is_file() and p.stat().st_size==item['bytes'] and digest(p)==item['sha256'],'Checkpoint artifact mismatch: '+str(p))


def directory_bytes(root):
    total=work=0
    for folder,dirs,files in os.walk(root):
        for name in files:
            p=Path(folder)/name
            try:size=p.stat().st_size
            except FileNotFoundError:continue
            total+=size
            if name.startswith('work.duckdb') or 'spill' in p.parts:work+=size
    return total,work


class Monitor:
    def __init__(self,root):
        self.root=Path(root);self.start=time.monotonic();self.phase='startup';self.data={};self.done=threading.Event()
        self.process=psutil.Process();self.baseline=self.process.memory_info().rss
        self.thread=threading.Thread(target=self.sample,daemon=True);self.thread.start()
    def sample(self):
        while not self.done.is_set():
            rss=self.process.memory_info().rss;total,work=directory_bytes(self.root)
            d=self.data.setdefault(self.phase,dict(rss_peak_sampled=0,trial_directory_peak_bytes=0,temporary_work_peak_bytes=0,samples=0))
            d.update(rss_peak_sampled=max(d['rss_peak_sampled'],rss),trial_directory_peak_bytes=max(d['trial_directory_peak_bytes'],total),temporary_work_peak_bytes=max(d['temporary_work_peak_bytes'],work),samples=d['samples']+1)
            self.done.wait(.1)
    def finish(self):
        self.done.set();self.thread.join()
        raw=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        return dict(elapsed_active_seconds=time.monotonic()-self.start,baseline_rss_bytes=self.baseline,
                    process_peak_rss_bytes=int(raw if sys.platform=='darwin' else raw*1024),
                    memory_highwater_source='getrusage RUSAGE_SELF;Darwin bytes/Linux KiB converted',
                    sampled_interval_seconds=.1,phases=self.data,final_directory_bytes=directory_bytes(self.root))


def connection(path=None,spill=None):
    c=duckdb.connect(str(path) if path else ':memory:')
    c.execute("SET memory_limit='512MB'");c.execute('SET threads=2')
    if spill:c.execute('SET temp_directory='+lit(str(spill)))
    return c


def selection_counts(evidence, *, selected_groups, metadata_rows):
    """Pure exact selection arithmetic; the caller identifies the input evidence.

    Missing evidence or malformed counters fails rather than becoming a zero.
    """
    require(type(metadata_rows) is int and metadata_rows >= 0, 'Invalid metadata row count')
    def count(value):
        require(type(value) is int and value >= 0, 'Invalid selection counter')
        return value
    groups=[]
    for scope,event in selected_groups:
        relations=[x for x in evidence['relation_stats'] if tuple(x['context'][1:3])==(scope,event)]
        require(bool(relations), 'Missing relation evidence for selected group')
        n=sum(count(x['distinct_pairs'])+count(x['distinct_left'])+count(x['distinct_right'])+1 for x in relations)
        n+=sum(count(x['comparison_rows']) for x in evidence['temporal_stats'] if (x['scope'],x['event_name'])==(scope,event))
        groups.append(n)
    return metadata_rows+sum(groups),groups


def expected_selection(registry_path='notes/phase2_board_screen_identity_validation_registry.json.gz'):
    """Private evidence loader: absent or corrupt registry propagates an error."""
    with gzip.open(registry_path,'rt') as h:
        evidence=decode_evidence(json.load(h))
    return selection_counts(evidence, selected_groups=GROUPS, metadata_rows=2377)


def initialize(root,monitor):
    monitor.phase='source_integrity_and_selection'
    source=Path('data/processed/phase2/28a_board_screen_identity.csv')
    before=digest(source);require(before==EXPECTED_SHA,'Source checksum changed')
    count,expected=expected_selection();require(count==1968235 and count<LIMIT,'Group closure exceeds bounded plan')
    plan=dict(version='sql28a.sharded.v1',source_path=str(source),source_sha256=before,source_bytes=source.stat().st_size,
              selected_rows=count,group_expected_rows=expected,groups=GROUPS,buckets=BUCKETS,routing_sql=ROUTING,
              script_sha256=digest(__file__),prototype_sha256=digest('scripts/prototype_phase2_board_screen_canonical.py'),
              duckdb_version=duckdb.__version__,memory_limit='512MB per connection',threads=2,
              disk_free_before=shutil.disk_usage('.').free,memory_before=psutil.virtual_memory()._asdict(),created_utc=utc())
    write_new(root/'plan.json',plan)
    c=connection(root/'work.duckdb',root/'spill')
    pred='row_type IN ('+','.join(lit(x) for x in META)+') OR ('+' OR '.join('(scope='+lit(scope)+' AND event_name='+lit(event)+')' for scope,event in GROUPS)+')'
    types={x:'VARCHAR' for x in COLUMNS}
    c.execute(f"CREATE TABLE original AS SELECT * REPLACE(cast(reported_month AS DATE) AS reported_month,cast(bucket AS BIGINT) AS bucket) FROM read_csv(?,columns=?,header=true,nullstr='',strict_mode=true) WHERE {pred} LIMIT {LIMIT+1}",[str(source),types])
    require(scalar(c,'SELECT count(*) FROM original')==count,'Source selection mismatch;no truncation allowed')
    canonicalize(c)
    files=[]
    for table,name in [('original','source_selection'),('contexts','contexts'),('metadata','metadata'),('pair_facts','canonical_pairs')]:
        p=root/(name+'.parquet');c.execute('COPY '+table+' TO '+lit(str(p))+" (FORMAT PARQUET,COMPRESSION ZSTD,COMPRESSION_LEVEL 3,ROW_GROUP_SIZE 8192)")
        files.append(artifact(p,scalar(c,'SELECT count(*) FROM '+table)))
    c.close();write_new(root/'INPUT_COMMITTED.json',dict(plan_sha256=digest(root/'plan.json'),artifacts=files))
    return plan


def resume_plan(root):
    plan=json.load(open(root/'plan.json'))
    require(plan['script_sha256']==digest(__file__) and plan['prototype_sha256']==digest('scripts/prototype_phase2_board_screen_canonical.py'),'Code changed since checkpoint')
    sealed=json.load(open(root/'INPUT_COMMITTED.json'))
    require(sealed['plan_sha256']==digest(root/'plan.json'),'Plan changed')
    verify_artifacts(sealed['artifacts'])
    require(plan['source_bytes']==Path(plan['source_path']).stat().st_size,'Source size changed')
    return plan


def completed_group(root,index):
    path=root/f'group_{index:02}'/'COMMITTED.json'
    if not path.exists():return None
    record=json.load(open(path));require(record['plan_sha256']==digest(root/'plan.json'),'Wrong plan in shard')
    require(record['group']==index and (record['scope'],record['event_name'])==GROUPS[index],'Wrong logical group receipt')
    verify_artifacts(record['artifacts']);return record


def cross_shard_stats(c):
    return c.execute("""WITH e AS(SELECT context_id,representation,relation,'left' direction,left_key det,right_key peer,bucket FROM routed UNION ALL SELECT context_id,representation,relation,'right',right_key,left_key,bucket FROM routed), local AS(SELECT context_id,representation,relation,direction,det,bucket,count(DISTINCT peer) degree FROM e GROUP BY ALL), g AS(SELECT context_id,representation,relation,direction,det,count(DISTINCT peer) degree,count(DISTINCT bucket) parts FROM e GROUP BY ALL), m AS(SELECT context_id,representation,relation,direction,det,max(degree) max_local_degree FROM local GROUP BY ALL)
        SELECT count(*) FILTER(WHERE parts>1),count(*) FILTER(WHERE g.degree>1 AND max_local_degree=1) FROM g JOIN m USING(context_id,representation,relation,direction,det)""").fetchone()


def process_group(root,index,plan,monitor):
    committed=completed_group(root,index)
    if committed:return committed,True
    folder=root/f'group_{index:02}';folder.mkdir(exist_ok=True,mode=0o700)
    attempts=list(folder.glob('attempt_*'));attempt=folder/f'attempt_{len(attempts)+1:03}'
    attempt.mkdir(mode=0o700,exist_ok=False)
    monitor.phase='group_'+str(index)
    scope,event=GROUPS[index];start=time.monotonic();c=connection(spill=attempt/'spill')
    c.execute('CREATE VIEW contexts AS SELECT * FROM read_parquet('+lit(str(root/'contexts.parquet'))+')')
    c.execute('CREATE VIEW metadata AS SELECT * FROM read_parquet('+lit(str(root/'metadata.parquet'))+') WHERE false')
    pred='scope='+lit(scope)+' AND event_name='+lit(event)
    c.execute('CREATE VIEW original AS SELECT * FROM read_parquet('+lit(str(root/'source_selection.parquet'))+') WHERE row_type IN ('+','.join(lit(x) for x in DERIVED)+') AND '+pred)
    c.execute('CREATE VIEW all_pairs AS SELECT * FROM read_parquet('+lit(str(root/'canonical_pairs.parquet'))+')')
    c.execute('CREATE TABLE routed AS SELECT p.*,'+ROUTING+' bucket FROM all_pairs p JOIN contexts c USING(context_id) WHERE '+pred)
    paths=[];items=[]
    for bucket in range(BUCKETS):
        p=attempt/f'pairs_{bucket:02}.parquet'
        c.execute('COPY (SELECT * EXCLUDE(bucket) FROM routed WHERE bucket='+str(bucket)+' ORDER BY context_id,representation,relation,left_key,right_key) TO '+lit(str(p))+" (FORMAT PARQUET,COMPRESSION ZSTD,COMPRESSION_LEVEL 3,ROW_GROUP_SIZE 8192)")
        paths.append(str(p));items.append(artifact(p,scalar(c,'SELECT count(*) FROM routed WHERE bucket='+str(bucket))))
    pathlist='['+','.join(lit(p) for p in paths)+']'
    c.execute('CREATE VIEW pair_facts AS SELECT * FROM read_parquet('+pathlist+')')
    require(scalar(c,'SELECT count(*) FROM pair_facts')==scalar(c,'SELECT count(*) FROM routed'),'Physical shard mass lost')
    # Exact canonical key/value multiset across all physical parts, before reconstruction.
    require(scalar(c,'SELECT count(*) FROM ((SELECT * EXCLUDE(bucket) FROM routed EXCEPT ALL SELECT * FROM pair_facts) UNION ALL (SELECT * FROM pair_facts EXCEPT ALL SELECT * EXCLUDE(bucket) FROM routed))')==0,'Sharding changed canonical facts')
    cross=cross_shard_stats(c)
    reconstruct(c);comparison=compare(c,'original','reconstructed',semantic=True)
    require(comparison['rows']==plan['group_expected_rows'][index],'Group reconstruction cardinality')
    out=attempt/'reconstructed.parquet'
    c.execute('COPY reconstructed TO '+lit(str(out))+" (FORMAT PARQUET,COMPRESSION ZSTD,COMPRESSION_LEVEL 3,ROW_GROUP_SIZE 8192)")
    c.execute('CREATE VIEW restored AS SELECT * FROM read_parquet('+lit(str(out))+')')
    stored=compare(c,'reconstructed','restored')
    items.append(artifact(out,comparison['rows']))
    c.close()
    record=dict(group=index,scope=scope,event_name=event,attempt=str(attempt),preserved_uncommitted_attempts=len(attempts),
                plan_sha256=digest(root/'plan.json'),input_rows=comparison['rows'],pair_rows=sum(x['rows'] for x in items[:-1]),
                physical_parts=BUCKETS,artifacts=items,comparison=comparison,stored_roundtrip=stored,
                cross_shard=dict(split_determinant_groups=cross[0],ambiguity_hidden_by_local_parts=cross[1]),elapsed_seconds=time.monotonic()-start)
    write_new(folder/'COMMITTED.json',record);return record,False


def global_validate(root,records,plan,monitor):
    monitor.phase='global_exact_comparison';c=connection(spill=root/'global_spill')
    c.execute('CREATE VIEW original AS SELECT * FROM read_parquet('+lit(str(root/'source_selection.parquet'))+')')
    outpaths=[record['artifacts'][-1]['path'] for record in records]
    pathlist='['+','.join(lit(p) for p in outpaths)+']'
    c.execute('CREATE VIEW all_reconstructed AS SELECT * FROM read_parquet('+lit(str(root/'metadata.parquet'))+') UNION ALL SELECT * FROM read_parquet('+pathlist+')')
    result=compare(c,'original','all_reconstructed',semantic=True)
    require(result['rows']==plan['selected_rows'],'Global shard combination mass')
    temporal=c.execute("SELECT count(*) FILTER(WHERE json_extract_string(metrics_json,'$.previous_observed_month') IS NOT NULL),count(*) FILTER(WHERE json_extract_string(metrics_json,'$.unobserved_month_gap')='true') FROM all_reconstructed WHERE row_type='global_temporal'").fetchone()
    c.close();result['temporal_comparisons']=temporal[0];result['temporal_gap_rows']=temporal[1]
    return result


def execute(root='/tmp/sql28a_sharded_trial_v1',stop_after=None,simulate_incomplete=False):
    os.umask(0o077);root=Path(root)
    require(shutil.disk_usage('.').free>8*1024**3,'Disk gate before writes')
    fresh=not root.exists();root.mkdir(mode=0o700,exist_ok=True)
    monitor=Monitor(root);run=dict(started_utc=utc(),mode='fresh' if fresh else 'resume',reused=[],executed=[])
    try:
        plan=initialize(root,monitor) if fresh else resume_plan(root)
        if (root/'COMPLETE.json').exists():
            final=json.load(open(root/'COMPLETE.json'))
            records=[completed_group(root,i) for i in range(len(GROUPS))]
            require(all(records),'Incomplete committed data')
            require(records==final['groups'],'Committed receipt changed since complete validation')
            run.update(status='IDEMPOTENT_REUSE',reused=list(range(len(GROUPS))),data_artifacts_unchanged=True)
            return final
        records=[]
        for index in range(len(GROUPS)):
            record,reused=process_group(root,index,plan,monitor);records.append(record)
            run['reused' if reused else 'executed'].append(index)
            print('Group',index,'REUSED' if reused else 'COMMITTED',record['input_rows'],flush=True)
            if stop_after is not None and len(records)==stop_after:
                if simulate_incomplete and index+1<len(GROUPS):
                    p=root/f'group_{index+1:02}'/'attempt_001';p.mkdir(mode=0o700,parents=True,exist_ok=False)
                    write_new(p/'UNCOMMITTED_TEST_MARKER.json',dict(purpose='intentional checkpoint recovery test;not data',plan_sha256=digest(root/'plan.json')))
                run['status']='CHECKPOINTED';return None
        combined=global_validate(root,records,plan,monitor)
        require(digest(plan['source_path'])==plan['source_sha256'],'Source checksum changed')
        result=dict(status='PASS',plan=plan,groups=records,comparison=combined,
                    physical_pair_bytes=sum(x['bytes'] for rec in records for x in rec['artifacts'][:-1]),
                    reconstructed_bytes=sum(rec['artifacts'][-1]['bytes'] for rec in records),
                    shared_metadata_bytes=(root/'metadata.parquet').stat().st_size,shared_context_bytes=(root/'contexts.parquet').stat().st_size,
                    source_selection_bytes=(root/'source_selection.parquet').stat().st_size,
                    underlying_date_sets='NOT VERIFIED from count-only CSV;authoritative reported_dates preserved;synthetic overlap unions tested',
                    source_sha256_after=plan['source_sha256'])
        require(sum(x['cross_shard']['ambiguity_hidden_by_local_parts'] for x in records)>0,'Cross-shard FD test not exercised')
        write_new(root/'COMPLETE.json',result)
        write_new(Path('notes/phase2_board_screen_sharded_trial.json'),result)
        run['status']='COMPLETE';return result
    except BaseException as exc:
        run.update(status='FAIL',reason=repr(exc));raise
    finally:
        run.update(ended_utc=utc(),resources=monitor.finish())
        n=len(list(root.glob('run_*.json')))+1;write_new(root/f'run_{n:03}.json',run)
        print(json.dumps({k:run[k] for k in ['status','reused','executed','resources']},indent=2),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--root',default='/tmp/sql28a_sharded_trial_v1');p.add_argument('--stop-after',type=int);p.add_argument('--simulate-incomplete',action='store_true')
    args=p.parse_args();execute(args.root,args.stop_after,args.simulate_incomplete)
