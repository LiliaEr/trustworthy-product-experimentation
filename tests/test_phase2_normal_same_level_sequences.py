"""SQL31 relational/normalization tests on generated inputs; never cloud or history reads."""
import json
from pathlib import Path
import re
import duckdb
import pytest
SQL=Path('sql/phase2/31_normal_same_level_sequences.sql').read_text()
BASELINE=Path('sql/phase2/31_normal_same_level_sequences_pre_optimization.sql').read_text()
L=1528848000000000
U=1538524800000000
M=60000000

def event(u,name,t,value=1,slot='int',records=1,conflict=False):
    slots={'string':None,'int':None,'float':None,'double':None}
    if records: slots[slot]=value
    if conflict: slots['string']='conflict'
    return (u,name,t,records,slots['string'],slots['int'],slots['float'],slots['double'])

def execute_generated(events, query, nested=False):
    con=duckdb.connect()
    con.execute('CREATE TABLE inputs(user_pseudo_id VARCHAR,event_name VARCHAR,event_timestamp BIGINT,level_key_records BIGINT,s VARCHAR,i BIGINT,f DOUBLE,d DOUBLE)')
    if events: con.executemany('INSERT INTO inputs VALUES (?,?,?,?,?,?,?,?)',events)
    con.execute('CREATE MACRO SAFE_DIVIDE(a,b) AS (a/NULLIF(b,0))')
    if not nested:
        sql='WITH inspected AS (SELECT user_pseudo_id,event_name,event_timestamp,level_key_records,struct_pack(string_value := s,int_value := i,float_value := f,double_value := d) AS l FROM inputs)'+query[query.index(', technical AS'):]
    else:
        con.execute('CREATE TABLE nested_inputs(user_pseudo_id VARCHAR,event_name VARCHAR,event_timestamp BIGINT,event_params STRUCT(key VARCHAR,value STRUCT(string_value VARCHAR,int_value BIGINT,float_value DOUBLE,double_value DOUBLE))[])')
        data=[]
        for u,name,t,records,s,i,f,d in events:
            value={'string_value':s,'int_value':i,'float_value':f,'double_value':d}
            params=[{'key':'irrelevant','value':{'string_value':'not a level','int_value':999,'float_value':None,'double_value':None}}]
            params += [{'key':'level','value':value} for _ in range(records)]
            data.append((u,name,t,params))
        if data: con.executemany('INSERT INTO nested_inputs VALUES (?,?,?,?)',data)
        extract=query[query.index('ARRAY(SELECT AS STRUCT'):query.index(' AS levels')]
        if 'p.value.*' in extract:
            replacement="list_transform(list_filter(event_params,lambda p : p.key='level'),lambda p : p.value)"
        else:
            # Same projected expressions; only nested-array/backend syntax adapted.
            fields=extract[extract.index('STRUCT')+6:extract.index('FROM UNNEST')].strip()
            for field in ['string_value','int_value','float_value','double_value']:
                expr="IF(p.value.string_value IS NULL,NULL,'present')" if field=='string_value' else 'p.value.'+field
                fields=fields.replace(expr+' AS '+field,field+' := '+expr)
            replacement="list_transform(list_filter(event_params,lambda p : p.key='level'),lambda p : struct_pack("+fields+"))"
        sql=query.replace(extract,replacement).replace('`firebase-public-project.analytics_153293282.events_*`','nested_inputs')
        sql=sql.replace("_TABLE_SUFFIX BETWEEN '20180612' AND '20181003'",'TRUE')
        sql=sql.replace('ARRAY_LENGTH(levels)','len(levels)').replace('levels[SAFE_OFFSET(0)]','levels[1]')
    sql=sql.replace('SAFE_CAST(', 'TRY_CAST(').replace('INT64','BIGINT').replace('IS_NAN(', 'isnan(').replace('IS_INF(', 'isinf(').replace('TO_JSON_STRING(', 'to_json(')
    # DuckDB COUNTIF differs on null-only groups; translate to SQL standard true-row count.
    while 'COUNTIF(' in sql:
        start=sql.index('COUNTIF(');pos=start+8;depth=1
        while depth:
            if sql[pos]=='(': depth+=1
            if sql[pos]==')': depth-=1
            pos+=1
        expr=sql[start+8:pos-1]
        sql=sql[:start]+'COUNT(*) FILTER (WHERE '+expr+')'+sql[pos:]
    rows=con.execute(sql).fetchall();con.close()
    return {(r[0],r[1],r[2]):json.loads(r[3]) for r in rows}

def run(events):
    revised=execute_generated(events,SQL)
    assert revised==execute_generated(events,BASELINE)
    return revised

def path(rows,w=30):return rows['paths','normal_first_start',w]

def test_order_repeats_ties_conflicts_and_unmatched():
    ev=[event('a','level_start',L),event('a','level_start',L+M),event('a','level_retry',L+2*M),
        event('a','level_fail',L+3*M),event('a','level_complete',L+4*M),event('a','level_end',L+4*M),
        event('tie','level_start',L),event('tie','level_complete',L),
        event('unmatched','level_complete',L),event('otherlevel','level_start',L,2),event('otherlevel','level_complete',L+M,3),
        event('ambiguous','level_start',L,1),event('ambiguous','level_start',L,2),
        event('both','level_start',L),event('both','level_complete',L+M),event('both','level_fail',L+M)]
    rows=run(ev);p=path(rows)
    assert p['eligible_ids']==4 and p['complete_path_ids']==2 and p['fail_path_ids']==2
    assert p['complete_path_share']==.5 and p['no_recorded_completion_ids']==2
    assert p['entry_outcome_tie_ids']==1 and p['completion_with_ambiguous_starts_ids']==1
    assert p['outcome_coemission_ids']==2 and p['fail_then_later_complete_ids']==1
    assert p['first_fail_complete_tie_ids']==1
    assert rows['unmatched_outcomes','level_complete',0]['without_strictly_prior_start_emissions']==3
    assert rows['unmatched_outcomes','level_complete',0]['unmatched_with_same_timestamp_start_emissions']==1
    assert rows['entry_diagnostics','normal_first_start',0]['ambiguous_multiple_first_levels_ids']==1

@pytest.mark.parametrize('w',[30,120,1440])
def test_strict_deadlines_and_maturity(w):
    t=U-w*M
    rows=run([event('exact','level_start',t),event('exact','level_complete',U),
              event('inside','level_start',t),event('inside','level_complete',U-1),
              event('immature','level_start',t+1),event('immature','level_complete',t+2)])
    assert path(rows,w)['eligible_ids']==2 and path(rows,w)['complete_path_ids']==1
    assert rows['eligibility','normal_first_start',w]['immature_ids']==1

def test_numeric_validity_and_first_anchor_not_reset():
    ev=[]
    for i,(v,slot,records,conflict) in enumerate([(0,'int',1,False),(-1,'int',1,False),(31,'double',1,False),
        (2**63-1,'int',1,False),(2,'float',1,False), (None,'int',0,False), (1,'int',2,False),
        (1,'int',1,True),('1','string',1,False),(1.5,'double',1,False),
        (float('inf'),'double',1,False),(float('nan'),'double',1,False),(9007199254740992,'double',1,False)]):
        ev.append(event(str(i),'level_start',L,v,slot,records,conflict))
    ev += [event('old','level_start',L-1),event('old','level_start',L+M),event('old','level_complete',L+2*M),
           event('invalidfirst','level_start',L,records=0),event('invalidfirst','level_start',L+M),
           event('badclock','level_start',None),event('badclock','level_start',L),event('','level_start',L)]
    rows=run(ev);c=rows['coverage','level_start',0]
    assert c['valid_level_events']==11 and c['missing_level_events']==2
    assert c['duplicate_level_key_events']==1 and c['invalid_present_level_events']==7
    assert path(rows)['eligible_ids']==5
    assert rows['entry_diagnostics','normal_first_start',0]['invalid_start_timestamp_ids']==1
    assert rows['eligibility','normal_first_start',30]['outside_entry_boundary_ids']==1

def test_repeated_same_time_starts_no_outcome_exclusivity():
    rows=run([event('a','level_start',L),event('a','level_start',L),event('a','level_complete',L+1),
              event('a','level_reset',L+2),event('a','level_fail',L+3),event('a','level_end',L+4)])
    p=path(rows)
    assert p['eligible_ids']==p['complete_path_ids']==p['reset_path_ids']==p['end_path_ids']==1
    assert p['complete_then_later_fail_ids']==p['completion_with_ambiguous_starts_ids']==1
    assert rows['entry_diagnostics','normal_first_start',0]['admitted_repeated_entry_start_ids']==1

def test_empty_grid_and_reconciliations():
    rows=run([])
    assert len(rows)==16
    for w in [30,120,1440]:
        p=path(rows,w)
        assert p['eligible_ids']==0 and p['complete_path_share'] is None
    rows=run([event('a','level_start',L),event('a','level_complete',L+1),event('b','level_start',L)])
    for w in [30,120,1440]:
        p=path(rows,w);e=rows['eligibility','normal_first_start',w]
        assert p['eligible_ids']==p['complete_path_ids']+p['no_recorded_completion_ids']==e['eligible_ids']
        assert e['admitted_ids']==e['eligible_ids']+e['immature_ids']+e['outside_entry_boundary_ids']

def test_start_at_completion_timestamp_is_ambiguous_linkage():
    rows=run([event('a','level_start',L),event('a','level_start',L+M),event('a','level_complete',L+M)])
    p=path(rows)
    assert p['complete_path_ids']==p['completion_with_ambiguous_starts_ids']==1
    assert p['intervening_start_before_completion_ids']==0
    assert p['later_start_outcome_tie_ids']==1


@pytest.mark.parametrize('string_value',[None,'',' ','1','arbitrary unrelated text'])
def test_nested_projection_preserves_null_presence_and_duplicate_keys(string_value):
    ev=[event('string','level_start',L,string_value,'string'),
        event('numeric','level_start',L,1,'double'),event('numeric','level_complete',L+1,1,'int'),
        event('duplicate','level_start',L,1,'int',2),event('missing','level_start',L,records=0),
        event('conflict','level_start',L,1,'int',1,True)]
    assert execute_generated(ev,SQL,nested=True)==execute_generated(ev,BASELINE,nested=True)
    # Independently supplied inspected-record interpretation must agree as well.
    assert execute_generated(ev,SQL,nested=True)==execute_generated(ev,BASELINE)
