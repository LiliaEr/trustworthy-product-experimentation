"""Bounded-memory full CSV28A validation using already installed DuckDB.

Only local aggregate CSV/temporary work database; no BigQuery or network imports,
no dependency changes, no cloud staging. Registry records exact aggregate checks
and gate/context evidence, not one redundant PASS per CSV record.
"""
import csv
import gzip
import hashlib
import json
from pathlib import Path
import duckdb
from scripts.validate_phase2_board_screen_identity import (
    Validator, catalog_from_sql, CONTEXT, MONTHS, SCHEMAS, SUMMARY, COLUMNS,
    DEFAULT_BASELINE, DEFAULT_INVENTORY, validation_inputs, verify_provenance,
)
from scripts.validate_phase2_level_identity import encode_evidence, decode_evidence


def digest(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as f:
        for b in iter(lambda:f.read(16*1024*1024),b''):h.update(b)
    return h.hexdigest()



def relation_eligibility_checks(coverage):
    """Keep strict G06/G07; separately test sufficient membership for joint-only D.

    Counterpart-only events are outside the original joint relation; they must
    remain in coverage/A and cannot be silently removed from other metrics.
    These predicates do not certify lookup FD, implementation or source transfer.
    """
    out=[]
    for row in coverage:
        ctx=tuple(row['context']);c=row['counts'];i=c['screen_id_valid_events']
        for gate,joint,peer in [('G06-rel',c['screen_class_joint_valid_events'],c['screen_class_valid_events'])]+(
                [('G07-rel',c['board_screen_joint_valid_events'],c['board_valid_events'])] if ctx[0]=='quickplay' else []):
            out.append(dict(name=gate+' joint-only eligibility '+str(ctx),
                            expected='all ID-valid events are in the original joint-valid relation',
                            actual=dict(id_valid=i,joint_valid=joint,counterpart_valid=peer),
                            status='NOT APPLICABLE' if i==0 else 'PASS' if i==joint else 'FAIL',
                            kind='empirical',source='CSV28A exact coverage; subset relation from original SQL predicates'))
    return out


def run(path, registry, *, db_path='/tmp/sql28a_offline_validation.duckdb', catalog=None, baseline_path=DEFAULT_BASELINE, inventory_path=DEFAULT_INVENTORY, expected_rows=None, expected_checksum=None):
    path=Path(path);before=digest(path)
    baseline, inventory, provenance = validation_inputs(path, baseline_path, inventory_path)
    with path.open(newline='') as h:
        if next(csv.reader(h))!=COLUMNS:raise ValueError('Column schema/order')
    con=duckdb.connect(db_path)
    con.execute("SET memory_limit='2GB'");con.execute('SET threads=4')
    con.execute("SET temp_directory='/tmp/sql28a_offline_validation_spill'")
    con.execute('SET preserve_insertion_order=false')
    # SQL operates ONLY on local files. The temporary DB is rebuildable work state.
    types={x:'VARCHAR' for x in COLUMNS}
    print('Loading local aggregate CSV',flush=True)
    con.execute('CREATE OR REPLACE TABLE r AS SELECT * EXCLUDE(metrics_json),CAST(metrics_json AS JSON) AS j FROM read_csv(?,columns=?,header=true,nullstr=\'\',strict_mode=true)',[str(path),types])
    total=con.execute('SELECT count(*) FROM r').fetchone()[0]
    catalog=catalog if catalog is not None else catalog_from_sql()
    meta=[]
    for row in con.execute("SELECT * FROM r WHERE row_type IN ('coverage','presence','parameter_quality','numeric_quality')").fetchall():
        d=dict(zip(COLUMNS,row));d['metrics_json']=d.pop('metrics_json') if 'metrics_json' in d else row[-1]
        meta.append(d)
    v=Validator();result=v.validate(meta,catalog,baseline,inventory,metadata_only=True)
    v.checks.extend(relation_eligibility_checks(result['coverage']))
    checks=v.checks
    if expected_rows is not None:v.equal('CSV row count versus completed job',expected_rows,total,source='Execution receipt vs complete CSV')
    if expected_checksum is not None:v.equal('CSV SHA256 versus export receipt',expected_checksum,before,source='Execution receipt vs complete CSV')
    def check(name,sql,expected=0):
        actual=con.execute(sql).fetchone()[0]
        v.equal(name,expected,actual,source='Entire CSV28A; exact local DuckDB check')
        return actual
    def querydict(sql):
        q=con.execute(sql);names=[x[0] for x in q.description]
        return [dict(zip(names,x)) for x in q.fetchall()]
    def lit(x):return "'"+x.replace("'","''")+"'"
    def jstr(field):return f"json_extract_string(j,'$.{field}')"
    def jint(field):return f"try_cast({jstr(field)} AS BIGINT)"
    def validint(field):return f"coalesce(json_type(j,'$.{field}') IN ('UBIGINT','BIGINT','VARCHAR') AND regexp_full_match({jstr(field)},'0|[1-9][0-9]*') AND {jint(field)} IS NOT NULL,false)"
    keys=','.join(COLUMNS[:-1])
    check('All-row NULL-aware key uniqueness',f'SELECT count(*) FROM (SELECT {keys},count(*) n FROM r GROUP BY ALL HAVING n>1)')
    check('All-row known A row types','SELECT count(*) FROM r WHERE row_type NOT IN ('+','.join(lit(k) for k in SCHEMAS)+') OR row_type IS NULL')
    for kind,fields in SCHEMAS.items():
        check('All-row exact JSON schema '+kind,"SELECT count(*) FROM r WHERE row_type="+lit(kind)+" AND list_sort(json_keys(j)) IS DISTINCT FROM list_sort(["+','.join(lit(f) for f in fields)+'])')
    # The metadata validator checks every metadata row. Large row types have their own vectorized checks below.
    ctxrows=[]
    for fam,scope,event in [(f,'event',e) for e,f in catalog.items()]+[(f,'family','__'+f.upper()+'__') for f in set(catalog.values())]:
        for period,month in [('all_period',None)]+[('month',m) for m in MONTHS]:ctxrows.append((len(ctxrows),fam,scope,event,period,month))
    con.execute('CREATE OR REPLACE TABLE contexts(cid INTEGER,family VARCHAR,scope VARCHAR,event_name VARCHAR,period_kind VARCHAR,reported_month VARCHAR)')
    con.executemany('INSERT INTO contexts VALUES (?,?,?,?,?,?)',ctxrows)
    ctxjoin=' AND '.join(f'r.{f} IS NOT DISTINCT FROM c.{f}' for f in CONTEXT)
    check('All-row valid scope/calendar population',f'SELECT count(*) FROM r WHERE NOT EXISTS(SELECT 1 FROM contexts c WHERE {ctxjoin})')
    check('A-only bucket NULL','SELECT count(*) FROM r WHERE bucket IS NOT NULL')
    check('Large-row representation/key validity',"""SELECT count(*) FROM r WHERE row_type IN ('relation_pair','relation_summary','global_dependency','global_temporal') AND (
        representation NOT IN ('raw','normalized') OR representation IS NULL OR entity_kind NOT IN ('board_screen','screen_class') OR entity_kind IS NULL OR
        (entity_kind='board_screen' AND family<>'quickplay') OR
        (row_type='relation_pair' AND (direction IS NOT NULL OR entity_key IS NULL OR counterpart_key IS NULL)) OR
        (row_type='relation_summary' AND (direction IS NOT NULL OR entity_key IS NOT NULL OR counterpart_key IS NOT NULL)) OR
        (row_type IN ('global_dependency','global_temporal') AND (direction NOT IN ('left_to_right','right_to_left') OR direction IS NULL OR entity_key IS NULL OR counterpart_key IS NOT NULL)) OR
        (row_type='global_temporal' AND period_kind<>'month'))""")
    for kind,fields in [('relation_pair',['event_count','reported_dates','rights_per_left','lefts_per_right']),('relation_summary',SUMMARY),
                        ('global_dependency',['counterpart_count','event_count']),('global_temporal',['counterpart_count','event_count'])]:
        check('All-row exact integer counts '+kind,'SELECT count(*) FROM r WHERE row_type='+lit(kind)+' AND NOT ('+' AND '.join(validint(f) for f in fields)+')')
    for field in CONTEXT+['representation']:
        check('Summary embedded context '+field,f"SELECT count(*) FROM r WHERE row_type='relation_summary' AND {jstr(field)} IS DISTINCT FROM {field}")
    check('Summary embedded relation',"SELECT count(*) FROM r WHERE row_type='relation_summary' AND json_extract_string(j,'$.relation') IS DISTINCT FROM entity_kind")
    for field in ['observed_set_changed','unobserved_month_gap']:
        check('Temporal nullable boolean '+field,f"SELECT count(*) FROM r WHERE row_type='global_temporal' AND json_type(j,'$.{field}') NOT IN ('NULL','BOOLEAN')")
    for field in ['added_counterparts','removed_counterparts']:
        check('Temporal nullable count '+field,f"SELECT count(*) FROM r WHERE row_type='global_temporal' AND json_type(j,'$.{field}')<>'NULL' AND NOT ({validint(field)})")
    if not result['technical_pass'] or any(c['status']=='FAIL' for c in checks if c['kind']=='technical'):
        raise AssertionError('Schema/metadata validation failed before relational checks')
    print('Metadata/schema checks passed; building exact local pair/dependency state',flush=True)
    con.execute(f"CREATE OR REPLACE TABLE pairs AS SELECT c.cid,r.representation rep,r.entity_kind rel,r.entity_key l,r.counterpart_key r,{jint('event_count')} n,{jint('reported_dates')} ndates,{jint('rights_per_left')} dl,{jint('lefts_per_right')} dr FROM r JOIN contexts c ON {ctxjoin} WHERE row_type='relation_pair'")
    con.execute("CREATE OR REPLACE TABLE edges AS SELECT cid,rep,rel,'left_to_right' dir,l det,r peer,n FROM pairs UNION ALL SELECT cid,rep,rel,'right_to_left',r,l,n FROM pairs")
    con.execute('CREATE OR REPLACE TABLE expected_dep AS SELECT cid,rep,rel,dir,det,count(*) degree,sum(n)::BIGINT n FROM edges GROUP BY ALL')
    con.execute(f"CREATE OR REPLACE TABLE dep AS SELECT c.cid,representation rep,entity_kind rel,direction dir,entity_key det,{jint('counterpart_count')} degree,{jint('event_count')} n FROM r JOIN contexts c ON {ctxjoin} WHERE row_type='global_dependency'")
    dkey='cid,rep,rel,dir,det'
    check('Exact full-history/monthly dependency rows',f'SELECT count(*) FROM expected_dep e FULL JOIN dep a USING({dkey}) WHERE e.n IS DISTINCT FROM a.n OR e.degree IS DISTINCT FROM a.degree')
    check('Pair event/date/degree bounds','SELECT count(*) FROM pairs WHERE n<=0 OR ndates<0 OR ndates>n OR dl<1 OR dr<1')
    check('Pair nonblank board/class values',"SELECT count(*) FROM pairs WHERE (rel='board_screen' AND trim(l)='') OR (rel='screen_class' AND trim(r)='')")
    check('Pair degrees reconstructed',"""SELECT count(*) FROM pairs p JOIN expected_dep dl ON p.cid=dl.cid AND p.rep=dl.rep AND p.rel=dl.rel AND dl.dir='left_to_right' AND p.l=dl.det JOIN expected_dep dr ON p.cid=dr.cid AND p.rep=dr.rep AND p.rel=dr.rel AND dr.dir='right_to_left' AND p.r=dr.det WHERE p.dl<>dl.degree OR p.dr<>dr.degree""")
    # Small summary grid: coverage joint mass vs relation rows, including empty populations.
    relation_stats=querydict("""SELECT p.cid,p.rep,p.rel,sum(p.n)::BIGINT joint_valid_events,count(*) distinct_pairs,count(distinct p.l) distinct_left,count(distinct p.r) distinct_right,
        count(distinct CASE WHEN p.dl>1 THEN p.l END) ambiguous_left,count(distinct CASE WHEN p.dr>1 THEN p.r END) ambiguous_right,
        sum(CASE WHEN p.dl>1 THEN p.n ELSE 0 END)::BIGINT events_affected_left,sum(CASE WHEN p.dr>1 THEN p.n ELSE 0 END)::BIGINT events_affected_right,
        sum(CASE WHEN p.dl>1 OR p.dr>1 THEN p.n ELSE 0 END)::BIGINT events_affected_either FROM pairs p GROUP BY ALL""")
    actual_summaries={}
    for row in con.execute("SELECT c.cid,representation,entity_kind,j FROM r JOIN contexts c ON "+ctxjoin+" WHERE row_type='relation_summary'").fetchall():
        actual_summaries[row[:3]]=json.loads(row[3])
    expected_summaries={(x['cid'],x['rep'],x['rel']):{k:x[k] for k in SUMMARY} for x in relation_stats}
    v.equal('G10 summary key completeness',set(expected_summaries),set(actual_summaries))
    counts_by_ctx={tuple(row['context']):row['counts'] for row in result['coverage']}
    bycid={c[0]:tuple(c[1:]) for c in ctxrows}
    for key,expected in expected_summaries.items():v.equal('G10 exact relation summary '+str(key),expected,{k:actual_summaries.get(key,{}).get(k) for k in SUMMARY})
    for cid,ctx in bycid.items():
        for rep in ['raw','normalized']:
            for rel in ['screen_class']+(['board_screen'] if ctx[0]=='quickplay' else []):
                stats=expected_summaries.get((cid,rep,rel),{});joint=counts_by_ctx[ctx][rel+'_joint_valid_events']
                v.equal('G05/G10 exact joint relation mass '+str((ctx,rep,rel)),joint,stats.get('joint_valid_events',0))
                ambiguous=stats.get('ambiguous_right' if rel=='board_screen' else 'ambiguous_left',0)
                v.gate(('G08' if rel=='board_screen' else 'G09')+' FD '+str((ctx,rep)),ambiguous==0,
                       dict(joint=joint,ambiguous=ambiguous,determinants=stats.get('distinct_right' if rel=='board_screen' else 'distinct_left',0)),applicable=bool(joint))
    # Exact raw key parse/bridge. Numeric strings in BigQuery raw INT64 JSON remain exact.
    con.execute("CREATE OR REPLACE TABLE raw_keys AS SELECT DISTINCT CASE WHEN rel='board_screen' THEN r ELSE l END raw FROM pairs WHERE rep='raw'")
    con.execute("ALTER TABLE raw_keys ADD COLUMN parsed JSON")
    con.execute('UPDATE raw_keys SET parsed=try_cast(raw AS JSON)')
    check('Raw screen schema',"""SELECT count(*) FROM raw_keys WHERE parsed IS NULL OR list_sort(json_keys(parsed)) IS DISTINCT FROM list_sort(['storage_type','int_value','float_value','double_value'])""")
    con.execute("CREATE OR REPLACE TABLE bridge AS SELECT *,json_extract_string(parsed,'$.storage_type') tag,CASE json_extract_string(parsed,'$.storage_type') WHEN 'INT64' THEN json_extract_string(parsed,'$.int_value') WHEN 'FLOAT' THEN json_extract_string(parsed,'$.float_value') WHEN 'DOUBLE' THEN json_extract_string(parsed,'$.double_value') END x FROM raw_keys")
    check('Raw screen slot validity',"""SELECT count(*) FROM bridge WHERE tag NOT IN ('INT64','FLOAT','DOUBLE') OR tag IS NULL OR x IS NULL OR
        (tag='INT64' AND (NOT regexp_full_match(x,'-?(0|[1-9][0-9]*)') OR try_cast(x AS BIGINT) IS NULL OR json_type(parsed,'$.float_value')<>'NULL' OR json_type(parsed,'$.double_value')<>'NULL')) OR
        (tag IN ('FLOAT','DOUBLE') AND (try_cast(x AS DOUBLE) IS NULL OR NOT isfinite(try_cast(x AS DOUBLE)) OR abs(try_cast(x AS DOUBLE))>9007199254740991 OR trunc(try_cast(x AS DOUBLE))<>try_cast(x AS DOUBLE) OR json_type(parsed,'$.int_value')<>'NULL' OR (tag='FLOAT' AND json_type(parsed,'$.double_value')<>'NULL') OR (tag='DOUBLE' AND json_type(parsed,'$.float_value')<>'NULL')))""")
    con.execute("ALTER TABLE bridge ADD COLUMN normalized VARCHAR")
    con.execute("UPDATE bridge SET normalized=CASE WHEN tag='INT64' THEN cast(try_cast(x AS BIGINT) AS VARCHAR) ELSE cast(try_cast(try_cast(x AS DOUBLE) AS BIGINT) AS VARCHAR) END")
    con.execute("CREATE OR REPLACE TABLE raw_collapsed AS SELECT p.cid,p.rel,b.normalized screen,CASE WHEN p.rel='board_screen' THEN p.l ELSE p.r END peer,sum(p.n)::BIGINT n FROM pairs p JOIN bridge b ON (CASE WHEN p.rel='board_screen' THEN p.r ELSE p.l END)=b.raw WHERE p.rep='raw' GROUP BY ALL")
    con.execute("CREATE OR REPLACE TABLE normalized_pairs AS SELECT cid,rel,CASE WHEN rel='board_screen' THEN r ELSE l END screen,CASE WHEN rel='board_screen' THEN l ELSE r END peer,n FROM pairs WHERE rep='normalized'")
    check('Normalized screen canonical INT64',"SELECT count(*) FROM normalized_pairs WHERE try_cast(screen AS BIGINT) IS NULL OR cast(try_cast(screen AS BIGINT) AS VARCHAR) IS DISTINCT FROM screen")
    check('G11 exact raw/normalized pair bridge','SELECT count(*) FROM raw_collapsed a FULL JOIN normalized_pairs b USING(cid,rel,screen,peer) WHERE a.n IS DISTINCT FROM b.n')
    v.gate('G11/G12 raw-normalized reconciliation',checks[-1]['status']=='PASS',dict(raw_distinct_keys=con.execute('SELECT count(*) FROM bridge').fetchone()[0],normalized_distinct_keys=con.execute('SELECT count(distinct normalized) FROM bridge').fetchone()[0]))
    print('Raw/normalized checks completed; reconstructing temporal sets',flush=True)
    con.execute("""CREATE OR REPLACE TABLE temporal_base AS SELECT e.*,c.family,c.scope,c.event_name,c.reported_month,
        lag(e.cid) OVER w previous_cid,lag(c.reported_month) OVER w previous_month FROM expected_dep e JOIN contexts c USING(cid) WHERE c.period_kind='month'
        WINDOW w AS (PARTITION BY c.family,c.scope,c.event_name,e.rep,e.rel,e.dir,e.det ORDER BY c.reported_month)""")
    con.execute("""CREATE OR REPLACE TABLE additions AS SELECT t.cid,t.rep,t.rel,t.dir,t.det,count(*) FILTER(WHERE prev.peer IS NULL)::BIGINT added FROM temporal_base t JOIN edges cur ON t.cid=cur.cid AND t.rep=cur.rep AND t.rel=cur.rel AND t.dir=cur.dir AND t.det=cur.det LEFT JOIN edges prev ON t.previous_cid=prev.cid AND t.rep=prev.rep AND t.rel=prev.rel AND t.dir=prev.dir AND t.det=prev.det AND cur.peer=prev.peer WHERE t.previous_cid IS NOT NULL GROUP BY ALL""")
    con.execute("""CREATE OR REPLACE TABLE removals AS SELECT t.cid,t.rep,t.rel,t.dir,t.det,count(*) FILTER(WHERE cur.peer IS NULL)::BIGINT removed FROM temporal_base t JOIN edges prev ON t.previous_cid=prev.cid AND t.rep=prev.rep AND t.rel=prev.rel AND t.dir=prev.dir AND t.det=prev.det LEFT JOIN edges cur ON t.cid=cur.cid AND t.rep=cur.rep AND t.rel=cur.rel AND t.dir=cur.dir AND t.det=cur.det AND prev.peer=cur.peer WHERE t.previous_cid IS NOT NULL GROUP BY ALL""")
    con.execute("""CREATE OR REPLACE TABLE expected_temporal AS SELECT t.cid,t.rep,t.rel,t.dir,t.det,t.degree,t.n,t.previous_month,a.added,b.removed,
        CASE WHEN t.previous_cid IS NOT NULL THEN a.added>0 OR b.removed>0 END changed,
        CASE WHEN t.previous_cid IS NOT NULL THEN date_diff('month',cast(t.previous_month AS DATE),cast(t.reported_month AS DATE))>1 END gap
        FROM temporal_base t LEFT JOIN additions a USING(cid,rep,rel,dir,det) LEFT JOIN removals b USING(cid,rep,rel,dir,det)""")
    con.execute(f"CREATE OR REPLACE TABLE actual_temporal AS SELECT c.cid,representation rep,entity_kind rel,direction dir,entity_key det,{jint('counterpart_count')} degree,{jint('event_count')} n,{jstr('previous_observed_month')} previous_month,{jint('added_counterparts')} added,{jint('removed_counterparts')} removed,try_cast({jstr('observed_set_changed')} AS BOOLEAN) changed,try_cast({jstr('unobserved_month_gap')} AS BOOLEAN) gap FROM r JOIN contexts c ON {ctxjoin} WHERE row_type='global_temporal'")
    check('G13 exact temporal sets/previous-observed/gaps',"SELECT count(*) FROM expected_temporal e FULL JOIN actual_temporal a USING(cid,rep,rel,dir,det) WHERE "+' OR '.join(f'e.{f} IS DISTINCT FROM a.{f}' for f in ['degree','n','previous_month','added','removed','changed','gap']))
    # Monthly/event aggregations preserve event counts, never sum nonadditive ID cardinalities.
    check('Pooled exact pair event mass',"""WITH actual AS(SELECT c.family,c.period_kind,c.reported_month,p.rep,p.rel,p.l,p.r,p.n FROM pairs p JOIN contexts c USING(cid) WHERE c.scope='family'), expected AS(SELECT c.family,c.period_kind,c.reported_month,p.rep,p.rel,p.l,p.r,sum(p.n)::BIGINT n FROM pairs p JOIN contexts c USING(cid) WHERE c.scope='event' GROUP BY ALL)
        SELECT count(*) FROM expected e FULL JOIN actual a ON e.family=a.family AND e.period_kind=a.period_kind AND e.reported_month IS NOT DISTINCT FROM a.reported_month AND e.rep=a.rep AND e.rel=a.rel AND e.l=a.l AND e.r=a.r WHERE e.n IS DISTINCT FROM a.n""")
    check('Monthly exact pair mass/calendar dates',"""WITH actual AS(SELECT c.family,c.scope,c.event_name,p.rep,p.rel,p.l,p.r,p.n,p.ndates FROM pairs p JOIN contexts c USING(cid) WHERE c.period_kind='all_period'), expected AS(SELECT c.family,c.scope,c.event_name,p.rep,p.rel,p.l,p.r,sum(p.n)::BIGINT n,sum(p.ndates)::BIGINT ndates FROM pairs p JOIN contexts c USING(cid) WHERE c.period_kind='month' GROUP BY ALL)
        SELECT count(*) FROM expected e FULL JOIN actual a USING(family,scope,event_name,rep,rel,l,r) WHERE e.n IS DISTINCT FROM a.n OR e.ndates IS DISTINCT FROM a.ndates""")
    # This equality is valid only after the metadata check verifies zero invalid-date source events.
    v.equal('Calendar equality prerequisite: invalid dates zero',0,sum(c['invalid_date_events'] for c in counts_by_ctx.values()))
    for name in ['G00 all technical reconciliation','G10 exact dependencies/summary','G13 temporal reconstruction']:
        v.gate(name,not any(c['status']=='FAIL' for c in checks if c['kind']=='technical'),dict(rows=total))
    v.unknown('G14 future D JOIN/user fields','Unique pair lookup is observable in A; future consumer JOIN and deferred user fields not executed')
    v.unknown('G15 common-source transfer','Unpinned wildcard read; no immutable common snapshot/source metadata manifest')
    rowcounts=dict(con.execute('SELECT row_type,count(*) FROM r GROUP BY row_type').fetchall())
    temporal_stats=querydict("""SELECT c.family,c.scope,c.event_name,t.rep,t.rel,t.dir,count(*) AS comparison_rows,count(*) FILTER(WHERE previous_month IS NULL) first_observations,count(*) FILTER(WHERE previous_month IS NOT NULL) comparisons,count(*) FILTER(WHERE changed) changed_rows,count(*) FILTER(WHERE gap) gap_rows,sum(coalesce(added,0)) added,sum(coalesce(removed,0)) removed FROM expected_temporal t JOIN contexts c USING(cid) GROUP BY ALL""")
    result=v.finish(defaultdict_dummy(rowcounts),{})
    result.update(row_counts=rowcounts,total_output_rows=total,coverage=[dict(context=k,counts=c) for k,c in counts_by_ctx.items()],
                  relation_stats=[dict(context=bycid[x['cid']],**x) for x in relation_stats],temporal_stats=temporal_stats,
                  raw_key_summary=querydict('SELECT tag,count(*) raw_keys,count(distinct normalized) normalized_keys FROM bridge GROUP BY tag'),
                  checksum_before=before,checksum_after=digest(path),source_sha256=provenance)
    verify_provenance(provenance)
    if before!=result['checksum_after']:raise AssertionError('CSV changed during offline processing')
    def clean(x):
        if isinstance(x,set):return sorted(x,key=repr)
        if isinstance(x,dict):return {k:clean(v) for k,v in x.items()}
        if isinstance(x,list):return [clean(v) for v in x]
        if isinstance(x,tuple):return tuple(clean(v) for v in x)
        return x
    result=clean(result)
    with gzip.open(registry,'wt',encoding='utf-8') as f:json.dump(encode_evidence(result),f,ensure_ascii=False,allow_nan=False)
    with gzip.open(registry,'rt',encoding='utf-8') as f:restored=decode_evidence(json.load(f))
    if result!=restored:raise AssertionError('Registry roundtrip loss')
    con.close()
    return result


def defaultdict_dummy(counts):
    # finish() needs only sizes; do not allocate one placeholder per CSV row.
    class Sized:
        def __init__(self,n):self.n=n
        def __len__(self):return self.n
    return {k:Sized(n) for k,n in counts.items()}


if __name__=='__main__':
    receipt=json.loads(Path('notes/phase2_board_screen_identity_execution_receipt.json').read_text())
    result=run('data/processed/phase2/28a_board_screen_identity.csv','notes/phase2_board_screen_identity_validation_registry.json.gz',expected_rows=receipt['row_count'],expected_checksum=receipt['csv_sha256'])
    print(json.dumps({k:result[k] for k in ['technical_pass','status_counts','row_counts','total_output_rows','checksum_before','checksum_after']},indent=2))
