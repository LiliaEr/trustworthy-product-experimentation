"""Generated-data execution of SQL30; no cloud calls or historical processing."""
from pathlib import Path
import duckdb
import pytest

SQL=Path('sql/phase2/30_common_population_activation.sql').read_text()
SQL29=Path('sql/phase2/29_recorded_open_activation.sql').read_text()
L=1528848000000000
U=1538524800000000
H=3600000000

def run(events):
    con=duckdb.connect()
    con.execute('CREATE TABLE events(user_pseudo_id VARCHAR,event_name VARCHAR,event_timestamp BIGINT)')
    if events:
        con.executemany('INSERT INTO events VALUES (?,?,?)',events)
    con.execute('CREATE MACRO SAFE_DIVIDE(a,b) AS (a / NULLIF(b,0))')
    sql=SQL.replace('`firebase-public-project.analytics_153293282.events_*`','events')
    sql=sql.replace("_TABLE_SUFFIX BETWEEN '20180612' AND '20181003'",'TRUE')
    sql=sql.replace('PERCENTILE_CONT(', 'quantile_cont(')
    result=con.execute(sql)
    names=[c[0] for c in result.description]
    rows={r[0]:dict(zip(names,r)) for r in result.fetchall()}
    con.close()
    return rows

def ev(u,name,t):
    return u,name,t

def test_reuses_sql29_source_and_anchor_logic_verbatim():
    assert SQL[SQL.index('WITH source AS'):SQL.index(', eligible AS')].strip()==SQL29[SQL29.index('WITH source AS'):SQL29.index('), horizons AS')]+')'

def test_nested_sets_strata_repeats_and_interpolated_quantiles():
    events=[]
    for i,seconds in enumerate([1,2,3,4,86400,604799]):
        u=str(i)
        events.extend([ev(u,'first_open',L),ev(u,'first_open',L+H),
                       ev(u,'level_start',L+seconds*1000000),
                       ev(u,'level_start_quickplay',L+seconds*1000000)])
        if i%2==0: events.append(ev(u,'level_complete',L-1))
    events.extend([ev('none','first_open',L),ev('none','level_start',L)])
    rows=run(events);a=rows['all']
    assert (a['eligible_users'],a['activated_24h_users'],a['activated_7d_users'])==(7,4,6)
    assert a['incremental_24h_to_7d_users']==2
    assert a['delay_24h_median_seconds']==2.5
    assert a['delay_24h_p75_seconds']==3.25
    assert a['delay_24h_p90_seconds']==pytest.approx(3.7)
    assert a['delay_24h_p95_seconds']==pytest.approx(3.85)
    for key in ['eligible_users','activated_24h_users','activated_7d_users','incremental_24h_to_7d_users','no_activation_24h_users','no_activation_7d_users']:
        assert a[key]==sum(rows[k][key] for k in rows if k!='all')
    assert rows['recorded_earlier_gameplay']['eligible_users']==3
    for r in rows.values():
        n=r['eligible_users'];a24=r['activated_24h_users'];a7=r['activated_7d_users']
        assert 0<=a24<=a7<=n and r['nesting_violation_users']==0
        assert a7-a24==r['incremental_24h_to_7d_users']
        assert r['activation_gain_percentage_points']==pytest.approx(100*(a7-a24)/n)
        for w in ['24h','7d']:
            assert r[f'activation_{w}_rate']+r[f'drop_off_{w}_rate']==pytest.approx(1)

def test_maturity_boundaries_anchor_and_tie():
    t=U-168*H
    rows=run([ev('exact','first_open',t),ev('exact','level_start',U),
        ev('inside','first_open',t),ev('inside','level_start',U-1),
        ev('immature','first_open',t+1),ev('immature','level_start',t+2),
        ev('old','first_open',L-1),ev('old','first_open',L),ev('old','level_start',L+1),
        ev('tie','first_open',L),ev('tie','level_start',L),
        ev('upper','first_open',U),ev('bad','first_open',None),ev('bad','first_open',L),
        ev('','first_open',L),ev('noopen','level_start',L)])
    a=rows['all']
    assert a['eligible_users']==3 and a['activated_24h_users']==0 and a['activated_7d_users']==1
    assert a['delay_24h_median_seconds'] is None
    assert a['delay_7d_median_seconds']==pytest.approx(604799.999999)
    assert rows['recorded_earlier_gameplay']['eligible_users']==0

@pytest.mark.parametrize('events',[[],[ev('x','level_start',L)]])
def test_empty_populations_have_three_rows_null_rates_quantiles(events):
    rows=run(events)
    assert len(rows)==3
    for r in rows.values():
        assert r['eligible_users']==0 and r['activated_7d_users']==0
        assert r['activation_24h_rate'] is None and r['activation_gain_percentage_points'] is None
        assert all(v is None for k,v in r.items() if k.startswith('delay_'))
