"""Run the actual query's relational logic on generated events via DuckDB.
Only the source table and BigQuery scalar spellings are adapted; no cloud access.
"""
from pathlib import Path
import duckdb
import pytest

SQL = Path('sql/phase2/29_recorded_open_activation.sql').read_text()
L = 1528848000000000
U = 1538524800000000
H = 3600000000


def run(events):
    con = duckdb.connect()
    con.execute('CREATE TABLE events(user_pseudo_id VARCHAR,event_name VARCHAR,event_timestamp BIGINT)')
    if events:
        con.executemany('INSERT INTO events VALUES (?,?,?)', events)
    con.execute('CREATE MACRO SAFE_DIVIDE(a,b) AS (a / NULLIF(b,0))')
    sql = SQL.replace('`firebase-public-project.analytics_153293282.events_*`', 'events')
    sql = sql.replace("_TABLE_SUFFIX BETWEEN '20180612' AND '20181003'", 'TRUE')
    result = con.execute(sql)
    names = [c[0] for c in result.description]
    rows = [dict(zip(names, row)) for row in result.fetchall()]
    con.close()
    return rows


def e(user, name, t):
    return user, name, t


def test_chronology_repeats_ties_and_reconciliation():
    rows = run([
        e('a','first_open',L),e('a','first_open',L+H),
        e('a','level_fail',L-H),e('a','level_start',L),
        e('a','level_start_quickplay',L+2*H),e('a','level_start',L+3*H),
        e('b','first_open',L),e('b','first_open',L),e('b','level_start',L),
        e('c','first_open',L),e('c','level_start',L+24*H),
        e('d','level_start',L),e('bad','first_open',0),
        e('bad','first_open',L),e('','first_open',L)])
    day, week = rows
    assert day['eligible_users'] == week['eligible_users'] == 3
    assert day['activated_users'] == 1 and week['activated_users'] == 2
    assert day['entry_timestamp_tie_users'] == 2
    assert day['tie_without_later_activation_users'] == 1
    assert day['earlier_gameplay_users'] == 1
    assert day['repeated_first_open_users'] == 2
    assert day['excess_first_open_events'] == 2
    assert day['repeated_entry_timestamp_open_users'] == 1
    assert day['activation_seconds_mean'] == 7200
    assert day['earliest_later_start_at_deadline_users'] == 1
    assert day['invalid_id_events'] == day['invalid_timestamp_events'] == 1
    for row in rows:
        assert row['eligible_users'] == row['activated_users'] + row['no_recorded_activation_users']
        assert row['activation_rate'] + row['drop_off_rate'] == pytest.approx(1)
        assert row['selected_identified_users'] == sum(row[k] for k in (
            'users_without_open','users_with_invalid_open_excluded','outside_boundary_users',
            'immature_users','eligible_users'))


@pytest.mark.parametrize('hours',[24,168])
def test_maturity_and_exact_deadline(hours):
    t = U-hours*H
    rows = run([e('exact','first_open',t), e('exact','level_start',U),
                e('late','first_open',t+1),e('late','level_start',t+2),
                e('inside','first_open',t),e('inside','level_start',U-1)])
    row = next(r for r in rows if r['window_hours']==hours)
    assert row['eligible_users']==2 and row['immature_users']==1
    assert row['activated_users']==1
    assert row['earliest_later_start_at_deadline_users']==1


def test_anchor_not_reset_and_lower_upper_boundaries():
    row = run([e('old','first_open',L-1),e('old','first_open',L+H),
               e('old','level_start',L+2*H),e('upper','first_open',U),
               e('lower','first_open',L),e('lower','level_start',L+1)])[0]
    assert row['outside_boundary_users']==2 and row['eligible_users']==1
    assert row['activation_seconds_min']==pytest.approx(.000001)


def test_zero_denominator():
    for row in run([e('only','level_start',L)]):
        assert row['eligible_users']==0
        assert row['activation_rate'] is None and row['drop_off_rate'] is None
        assert row['activation_seconds_mean'] is None
