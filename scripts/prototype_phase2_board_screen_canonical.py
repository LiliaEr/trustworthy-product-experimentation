"""Bounded local SQL28A canonical prototype; never imports a BigQuery client.

Complete declared contexts, not an arbitrary sample of determinant rows. Existing
files are never overwritten/deleted; unexpected mismatch fails closed.
"""
import csv
import gzip
import hashlib
import json
import os
import shutil
from pathlib import Path
import duckdb
from scripts.merge_phase2_board_screen_modules import COLUMNS
from scripts.validate_phase2_board_screen_identity import SCHEMAS
from scripts.validate_phase2_board_screen_identity_large import digest
from scripts.validate_phase2_level_identity import decode_evidence

META=('coverage','presence','parameter_quality','numeric_quality')
DERIVED=('relation_pair','relation_summary','global_dependency','global_temporal')
CLOSED=(('event','level_end'),('event','level_reset_quickplay'),
        ('event','in_app_purchase'),('family','__NORMAL__'))
LIMIT=500000
EXPECTED_SHA='36dfff6dde1d0dffa9c8fe529e06f98e5ef1ec6f3bfb7716abccf658888b9250'
CONTEXT=['family','scope','event_name','period_kind','reported_month']
SQLTYPES=['VARCHAR']*5+['DATE']+['VARCHAR']*5+['BIGINT','VARCHAR']


def require(condition,reason):
    if not condition:raise AssertionError(reason)


def lit(x):return "'"+x.replace("'","''")+"'"


def scalar(con,sql):return con.execute(sql).fetchone()[0]


def unique(con,table,keys):
    require(scalar(con,f'SELECT count(*) FROM (SELECT {",".join(keys)},count(*) n FROM {table} GROUP BY ALL HAVING n>1)')==0,
            'Duplicate key in '+table)


def validate_original(con):
    schema=con.execute('DESCRIBE original').fetchall()
    require([x[0] for x in schema]==COLUMNS and [x[1] for x in schema]==SQLTYPES,'Original schema/types')
    unique(con,'original',COLUMNS[:-1])
    require(scalar(con,'SELECT count(*) FROM original WHERE NOT json_valid(metrics_json)')==0,'Malformed JSON')
    require(scalar(con,'SELECT count(*) FROM original WHERE row_type NOT IN ('+','.join(lit(x) for x in META+DERIVED)+')')==0,'Unknown row type')
    for kind in DERIVED:
        fields=SCHEMAS[kind]
        require(scalar(con,'SELECT count(*) FROM original WHERE row_type='+lit(kind)+' AND list_sort(json_keys(metrics_json)) IS DISTINCT FROM list_sort(['+','.join(lit(f) for f in fields)+'])')==0,'Derivative JSON schema '+kind)


def canonicalize(con):
    validate_original(con)
    con.execute('CREATE TABLE contexts AS SELECT row_number() OVER(ORDER BY '+','.join(CONTEXT)+')::BIGINT context_id,* FROM (SELECT DISTINCT '+','.join(CONTEXT)+' FROM original)')
    con.execute('CREATE TABLE metadata AS SELECT * FROM original WHERE row_type IN ('+','.join(lit(x) for x in META)+')')
    join=' AND '.join(f'o.{f} IS NOT DISTINCT FROM c.{f}' for f in CONTEXT)
    con.execute(f"""CREATE TABLE pair_facts AS SELECT c.context_id,o.representation,o.entity_kind relation,
        o.entity_key left_key,o.counterpart_key right_key,
        cast(json_extract_string(metrics_json,'$.event_count') AS BIGINT) event_count,
        cast(json_extract_string(metrics_json,'$.reported_dates') AS BIGINT) reported_dates
        FROM original o JOIN contexts c ON {join} WHERE row_type='relation_pair'""")
    require(scalar(con,"SELECT count(*) FROM original WHERE row_type='relation_pair'")==scalar(con,'SELECT count(*) FROM pair_facts'),'Context JOIN multiplied or lost rows')


def validate_canonical(con):
    unique(con,'contexts',['context_id']);unique(con,'contexts',CONTEXT)
    unique(con,'pair_facts',['context_id','representation','relation','left_key','right_key'])
    unique(con,'metadata',COLUMNS[:-1])
    require(scalar(con,"SELECT count(*) FROM pair_facts WHERE left_key IS NULL OR right_key IS NULL OR trim(left_key)='' OR trim(right_key)='' OR event_count<=0 OR reported_dates<0 OR reported_dates>event_count OR representation NOT IN ('raw','normalized') OR relation NOT IN ('board_screen','screen_class')")==0,'Missing/invalid counterpart or pair metric')
    require(scalar(con,'SELECT count(*) FROM pair_facts p WHERE NOT EXISTS(SELECT 1 FROM contexts c WHERE c.context_id=p.context_id)')==0,'Missing context counterpart')


def reconstruct(con):
    validate_canonical(con)
    con.execute("""CREATE TABLE edges AS SELECT context_id,representation,relation,'left_to_right' direction,left_key determinant,right_key counterpart,event_count FROM pair_facts
        UNION ALL SELECT context_id,representation,relation,'right_to_left',right_key,left_key,event_count FROM pair_facts""")
    con.execute('CREATE TABLE deps AS SELECT context_id,representation,relation,direction,determinant,count(DISTINCT counterpart)::BIGINT counterpart_count,sum(event_count)::BIGINT event_count FROM edges GROUP BY ALL')
    con.execute("""CREATE TABLE degrees AS SELECT p.*,l.counterpart_count rights_per_left,r.counterpart_count lefts_per_right
        FROM pair_facts p JOIN deps l ON p.context_id=l.context_id AND p.representation=l.representation AND p.relation=l.relation AND l.direction='left_to_right' AND p.left_key=l.determinant
        JOIN deps r ON p.context_id=r.context_id AND p.representation=r.representation AND p.relation=r.relation AND r.direction='right_to_left' AND p.right_key=r.determinant""")
    require(scalar(con,'SELECT count(*) FROM degrees')==scalar(con,'SELECT count(*) FROM pair_facts'),'Degree JOIN multiplication')
    con.execute("""CREATE TABLE summaries AS SELECT context_id,representation,relation,sum(event_count)::BIGINT joint_valid_events,count(*)::BIGINT distinct_pairs,
        count(DISTINCT left_key)::BIGINT distinct_left,count(DISTINCT right_key)::BIGINT distinct_right,
        count(DISTINCT CASE WHEN rights_per_left>1 THEN left_key END)::BIGINT ambiguous_left,
        count(DISTINCT CASE WHEN lefts_per_right>1 THEN right_key END)::BIGINT ambiguous_right,
        sum(CASE WHEN rights_per_left>1 THEN event_count ELSE 0 END)::BIGINT events_affected_left,
        sum(CASE WHEN lefts_per_right>1 THEN event_count ELSE 0 END)::BIGINT events_affected_right,
        sum(CASE WHEN rights_per_left>1 OR lefts_per_right>1 THEN event_count ELSE 0 END)::BIGINT events_affected_either FROM degrees GROUP BY ALL""")
    con.execute("""CREATE TABLE temporal_base AS SELECT d.*,c.reported_month,
        lag(d.context_id) OVER w previous_context,lag(c.reported_month) OVER w previous_month
        FROM deps d JOIN contexts c USING(context_id) WHERE c.period_kind='month'
        WINDOW w AS(PARTITION BY c.family,c.scope,c.event_name,d.representation,d.relation,d.direction,d.determinant ORDER BY c.reported_month)""")
    key='context_id,representation,relation,direction,determinant'
    con.execute("""CREATE TABLE adds AS SELECT t.context_id,t.representation,t.relation,t.direction,t.determinant,count(*) FILTER(WHERE prev.counterpart IS NULL)::BIGINT added
        FROM temporal_base t JOIN edges cur ON t.context_id=cur.context_id AND t.representation=cur.representation AND t.relation=cur.relation AND t.direction=cur.direction AND t.determinant=cur.determinant
        LEFT JOIN edges prev ON t.previous_context=prev.context_id AND t.representation=prev.representation AND t.relation=prev.relation AND t.direction=prev.direction AND t.determinant=prev.determinant AND cur.counterpart=prev.counterpart
        WHERE t.previous_context IS NOT NULL GROUP BY ALL""")
    con.execute("""CREATE TABLE removes AS SELECT t.context_id,t.representation,t.relation,t.direction,t.determinant,count(*) FILTER(WHERE cur.counterpart IS NULL)::BIGINT removed
        FROM temporal_base t JOIN edges prev ON t.previous_context=prev.context_id AND t.representation=prev.representation AND t.relation=prev.relation AND t.direction=prev.direction AND t.determinant=prev.determinant
        LEFT JOIN edges cur ON t.context_id=cur.context_id AND t.representation=cur.representation AND t.relation=cur.relation AND t.direction=cur.direction AND t.determinant=cur.determinant AND cur.counterpart=prev.counterpart
        WHERE t.previous_context IS NOT NULL GROUP BY ALL""")
    con.execute(f"""CREATE TABLE temporal AS SELECT t.*,a.added,b.removed,
        CASE WHEN previous_context IS NOT NULL THEN added>0 OR removed>0 END changed,
        CASE WHEN previous_context IS NOT NULL THEN date_diff('month',previous_month,reported_month)>1 END gap
        FROM temporal_base t LEFT JOIN adds a USING({key}) LEFT JOIN removes b USING({key})""")
    outer=lambda kind,rep,rel,direction='NULL::VARCHAR',entity='NULL::VARCHAR',peer='NULL::VARCHAR':f"'{kind}' row_type,c.family,c.scope,c.event_name,c.period_kind,c.reported_month,{rep} representation,{rel} entity_kind,{direction} direction,{entity} entity_key,{peer} counterpart_key,NULL::BIGINT bucket,"
    pair=outer('relation_pair','p.representation','p.relation',entity='p.left_key',peer='p.right_key')+"cast(to_json(struct_pack(event_count:=p.event_count,reported_dates:=p.reported_dates,rights_per_left:=p.rights_per_left,lefts_per_right:=p.lefts_per_right)) AS VARCHAR) metrics_json FROM degrees p JOIN contexts c USING(context_id)"
    fields=['joint_valid_events','distinct_pairs','distinct_left','distinct_right','ambiguous_left','ambiguous_right','events_affected_left','events_affected_right','events_affected_either']
    summary=outer('relation_summary','s.representation','s.relation')+"cast(to_json(struct_pack("+','.join(f'{f}:=c.{f}' for f in CONTEXT)+",representation:=s.representation,relation:=s.relation,"+','.join(f'{f}:=s.{f}' for f in fields)+")) AS VARCHAR) metrics_json FROM summaries s JOIN contexts c USING(context_id)"
    dep=outer('global_dependency','d.representation','d.relation','d.direction','d.determinant')+"cast(to_json(struct_pack(counterpart_count:=d.counterpart_count,event_count:=d.event_count)) AS VARCHAR) metrics_json FROM deps d JOIN contexts c USING(context_id)"
    temp=outer('global_temporal','t.representation','t.relation','t.direction','t.determinant')+"cast(to_json(struct_pack(counterpart_count:=t.counterpart_count,event_count:=t.event_count,previous_observed_month:=t.previous_month,added_counterparts:=t.added,removed_counterparts:=t.removed,observed_set_changed:=t.changed,unobserved_month_gap:=t.gap)) AS VARCHAR) metrics_json FROM temporal t JOIN contexts c USING(context_id)"
    con.execute('CREATE TABLE reconstructed AS SELECT * FROM metadata UNION ALL SELECT '+pair+' UNION ALL SELECT '+summary+' UNION ALL SELECT '+dep+' UNION ALL SELECT '+temp)
    unique(con,'reconstructed',COLUMNS[:-1])


def compare(con,left,right,*,semantic=False):
    l=con.execute('DESCRIBE '+left).fetchall();r=con.execute('DESCRIBE '+right).fetchall()
    require([(x[0],x[1]) for x in l]==[(x[0],x[1]) for x in r],'Schema/type mismatch '+right)
    unique(con,left,COLUMNS[:-1]);unique(con,right,COLUMNS[:-1])
    count_l=scalar(con,'SELECT count(*) FROM '+left);count_r=scalar(con,'SELECT count(*) FROM '+right)
    require(count_l==count_r,'Cardinality mismatch '+right)
    if not semantic:
        n=scalar(con,f'SELECT count(*) FROM ((SELECT * FROM {left} EXCEPT ALL SELECT * FROM {right}) UNION ALL (SELECT * FROM {right} EXCEPT ALL SELECT * FROM {left}))')
    else:
        join=' AND '.join(f'o.{x} IS NOT DISTINCT FROM r.{x}' for x in COLUMNS[:-1])
        cases=[]
        for kind in DERIVED:
            predicates=["list_sort(json_keys(o.metrics_json)) IS DISTINCT FROM list_sort(json_keys(r.metrics_json))"]
            for field in SCHEMAS[kind]:
                predicates += [f"json_type(o.metrics_json,'$.{field}') IS DISTINCT FROM json_type(r.metrics_json,'$.{field}')",
                               f"cast(json_extract(o.metrics_json,'$.{field}') AS VARCHAR) IS DISTINCT FROM cast(json_extract(r.metrics_json,'$.{field}') AS VARCHAR)"]
            cases.append('WHEN o.row_type='+lit(kind)+' THEN ('+' OR '.join(predicates)+')')
        predicate='CASE '+' '.join(cases)+' ELSE o.metrics_json IS DISTINCT FROM r.metrics_json END'
        n=scalar(con,f'SELECT count(*) FROM {left} o FULL JOIN {right} r ON {join} WHERE o.row_type IS NULL OR r.row_type IS NULL OR ({predicate})')
    require(n==0,'Exact key/value/JSON-type mismatch '+right+': '+str(n))
    return dict(rows=count_l,mismatches=n,schema_types='PASS',keys='PASS',null_semantics='PASS',values='PASS')


def expected_rows(registry):
    n=2377
    for scope,event in CLOSED:
        n+=sum(x['distinct_pairs']+x['distinct_left']+x['distinct_right']+1 for x in registry['relation_stats'] if tuple(x['context'][1:3])==(scope,event))
        n+=sum(x['comparison_rows'] for x in registry['temporal_stats'] if (x['scope'],x['event_name'])==(scope,event))
    return n


def measure_formats(con,target):
    require(shutil.disk_usage(target).free>4*1024**3,'Insufficient disk before format probes')
    require(not any((target/name).exists() for name in ['source_sample.csv','source_sample.csv.gz','source_sample_zstd.parquet','source_sample_snappy.parquet']),'Never overwrite format probes')
    result=dict(checks={})
    csv_path=target/'source_sample.csv'
    con.execute('COPY (SELECT * FROM original ORDER BY '+','.join(COLUMNS[:-1])+') TO '+lit(str(csv_path))+" (HEADER,DELIMITER ',',NULL '',QUOTE '\"')")
    require(csv_path.stat().st_size<256*1024**2,'Sample CSV byte budget exceeded')
    readtypes='{'+','.join(lit(x)+':'+lit(t) for x,t in zip(COLUMNS,SQLTYPES))+'}'
    con.execute('CREATE VIEW csv_roundtrip AS SELECT * FROM read_csv('+lit(str(csv_path))+',columns='+readtypes+",header=true,nullstr='',strict_mode=true)")
    result['checks']['csv']=compare(con,'original','csv_roundtrip')
    gz_path=target/'source_sample.csv.gz'
    with csv_path.open('rb') as src,gz_path.open('xb') as dest:
        with gzip.GzipFile(filename='',fileobj=dest,mode='wb',mtime=0,compresslevel=6) as out:shutil.copyfileobj(src,out,1024**2)
    h=hashlib.sha256()
    with gzip.open(gz_path,'rb') as f:
        for block in iter(lambda:f.read(1024**2),b''):h.update(block)
    require(h.hexdigest()==digest(csv_path),'gzip byte roundtrip')
    result['checks']['gzip']=dict(decompressed_sha256=h.hexdigest(),byte_roundtrip='PASS')
    sizes=dict(CSV=csv_path.stat().st_size,gzip=gz_path.stat().st_size)
    for codec in ['ZSTD','SNAPPY']:
        p=target/('source_sample_'+codec.lower()+'.parquet')
        options=',COMPRESSION_LEVEL 3' if codec=='ZSTD' else ''
        con.execute('COPY (SELECT * FROM original ORDER BY '+','.join(COLUMNS[:-1])+') TO '+lit(str(p))+f' (FORMAT PARQUET,COMPRESSION {codec}{options},ROW_GROUP_SIZE 8192)')
        con.execute('CREATE VIEW parquet_'+codec+' AS SELECT * FROM read_parquet('+lit(str(p))+')')
        result['checks'][codec]=compare(con,'original','parquet_'+codec)
        sizes[codec]=p.stat().st_size
    result['format_bytes']=sizes;result['sample_compression_ratios']={k:sizes['CSV']/v for k,v in sizes.items()}
    return result


def main(output='/tmp/sql28a_canonical_prototype_v1'):
    os.umask(0o077)
    source=Path('data/processed/phase2/28a_board_screen_identity.csv')
    free=shutil.disk_usage('.').free
    require(free>4*1024**3,'Insufficient free space before prototype writes')
    before=digest(source);require(before==EXPECTED_SHA,'Source checksum changed;stop')
    target=Path(output);target.mkdir(mode=0o700,parents=False,exist_ok=False)
    result=dict(source_path=str(source),source_sha256_before=before,disk_free_before=free,
                closed_contexts=CLOSED,metadata='all original2377 rows',row_limit=LIMIT,
                memory_limit='512MB DuckDB;peak total RSS not measured',representative=False,
                duckdb_version=duckdb.__version__,output=str(target),checks={})
    try:
        registry=decode_evidence(json.load(gzip.open('notes/phase2_board_screen_identity_validation_registry.json.gz','rt')))
        n=expected_rows(registry);require(n==491368 and n<LIMIT,'Unexpected planned sample cardinality')
        con=duckdb.connect();con.execute("SET memory_limit='512MB'");con.execute('SET threads=2')
        con.execute("SET temp_directory="+lit(str(target/'work_spill')))
        pred='row_type IN ('+','.join(lit(x) for x in META)+') OR ('+' OR '.join('(scope='+lit(scope)+' AND event_name='+lit(event)+')' for scope,event in CLOSED)+')'
        typed={x:'VARCHAR' for x in COLUMNS}
        con.execute(f"CREATE TABLE original AS SELECT * REPLACE(try_cast(reported_month AS DATE) AS reported_month,try_cast(bucket AS BIGINT) AS bucket) FROM read_csv(?,columns=?,header=true,nullstr='',strict_mode=true) WHERE {pred} LIMIT {LIMIT+1}",[str(source),typed])
        count=scalar(con,'SELECT count(*) FROM original');require(count==n,'Selection mismatch;do not alter selection/bound')
        result['sample_rows']=count;result['row_counts']=dict(con.execute('SELECT row_type,count(*) FROM original GROUP BY row_type').fetchall())
        print('Selected closed source contexts',count,result['row_counts'],flush=True)
        canonicalize(con)
        result['canonical_rows']={t:scalar(con,'SELECT count(*) FROM '+t) for t in ['contexts','metadata','pair_facts']}
        # Persist only canonical inputs, then reconstruct FROM THEIR RELOADED PARQUET.
        canonical_files={}
        for table in ['contexts','metadata','pair_facts']:
            p=target/(table+'.parquet')
            con.execute(f"COPY {table} TO {lit(str(p))} (FORMAT PARQUET,COMPRESSION ZSTD,COMPRESSION_LEVEL 3,ROW_GROUP_SIZE 8192)")
            canonical_files[table]=dict(path=str(p),bytes=p.stat().st_size,sha256=digest(p),rows=result['canonical_rows'][table])
            con.execute('ALTER TABLE '+table+' RENAME TO before_'+table)
            con.execute('CREATE VIEW '+table+' AS SELECT * FROM read_parquet('+lit(str(p))+')')
            require(scalar(con,'SELECT count(*) FROM ((SELECT * FROM before_'+table+' EXCEPT ALL SELECT * FROM '+table+') UNION ALL (SELECT * FROM '+table+' EXCEPT ALL SELECT * FROM before_'+table+'))')==0,'Canonical Parquet roundtrip '+table)
        reconstruct(con);result['checks']['canonical_reconstruction']=compare(con,'original','reconstructed',semantic=True)
        print('Exact canonical reconstruction PASS',flush=True)
        formats=measure_formats(con,target)
        result['checks'].update(formats['checks'])
        result['format_bytes']=formats['format_bytes'];result['sample_compression_ratios']=formats['sample_compression_ratios']
        result['canonical_files']=canonical_files;result['canonical_bundle_bytes']=sum(x['bytes'] for x in canonical_files.values())
        result['dimensions']={field:dict(con.execute('SELECT coalesce(cast('+field+" AS VARCHAR),'__SQL_NULL__'),count(*) FROM original GROUP BY ALL").fetchall()) for field in ['row_type','family','scope','period_kind','representation','entity_kind','direction']}
        result['source_sha256_after']=digest(source);require(result['source_sha256_after']==before,'Source mutated')
        result['status']='PASS';con.close()
        (target/'manifest.json').write_text(json.dumps(result,indent=2)+'\n')
        Path('notes/phase2_board_screen_canonical_prototype.json').write_text(json.dumps(result,indent=2)+'\n')
        print(json.dumps({k:result[k] for k in ['status','sample_rows','canonical_rows','format_bytes','canonical_bundle_bytes','checks']},indent=2),flush=True)
        return result
    except BaseException as exc:
        result.update(status='FAIL',reason=repr(exc),source_sha256_after=digest(source))
        (target/'failure.json').write_text(json.dumps(result,indent=2)+'\n')
        raise


if __name__=='__main__':main()
