"""Offline reconciliation of executed SQL27 aggregates; no network/client imports.

Run from repository root: .venv/bin/python -B scripts/validate_phase2_level_identity.py
Writes inspectable expected/actual assertions and descriptive tables to /tmp only.
This does not independently reconstruct source event records or attempt identities.
"""
import csv
import gzip
import hashlib
import json
import math
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

csv.field_size_limit(10_000_000)
BASE = Path('data/processed/phase2')
EVENTS = ['level_start', 'level_end', 'level_complete', 'level_fail', 'level_retry',
          'level_reset', 'level_up', 'completed_5_levels', 'post_score']
CORE = set(EVENTS[:6])
COLS = ['row_type','scope','event_name','period_kind','reported_month','representation',
        'direction','level_key','level_name','storage_type','metrics_json']
checks = []
CODEC_TAG = '__phase2_validation_codec__'
CODEC_VERSION = 'phase2.lossless.v1'


def encode_evidence(value):
    """Lossless JSON tree; composite-key mappings are ordered key/value entries.

    Ordinary string-key dictionaries stay readable. A dictionary containing the
    reserved tag is itself encoded as entries, preventing tag collisions.
    Floats use hex to preserve type/precision/signed zero and nonfinite values.
    No skipkeys, stringification of composite keys or evidence deletion.
    """
    if type(value) is dict:
        if all(type(k) is str for k in value) and CODEC_TAG not in value:
            return {k: encode_evidence(v) for k, v in value.items()}
        return {CODEC_TAG: 'mapping', 'entries': [
            {'key': encode_evidence(k), 'value': encode_evidence(v)}
            for k, v in value.items()]}
    if type(value) is tuple:
        return {CODEC_TAG: 'tuple', 'items': [encode_evidence(v) for v in value]}
    if type(value) is list:
        return [encode_evidence(v) for v in value]
    if type(value) is float:
        return {CODEC_TAG: 'float', 'hex': value.hex(), 'decimal_repr': repr(value)}
    if type(value) is date:
        return {CODEC_TAG: 'date', 'iso': value.isoformat()}
    if value is None or type(value) in (str, int, bool):
        return value
    raise TypeError(f'Unsupported evidence type: {type(value).__name__}')


def decode_evidence(value):
    """Reconstruct all encoded key components and values without type coercion."""
    if type(value) is list:
        return [decode_evidence(v) for v in value]
    if type(value) is not dict:
        return value
    if CODEC_TAG not in value:
        return {k: decode_evidence(v) for k, v in value.items()}
    kind = value[CODEC_TAG]
    if kind == 'tuple':
        return tuple(decode_evidence(v) for v in value['items'])
    if kind == 'mapping':
        result = {}
        for entry in value['entries']:
            key = decode_evidence(entry['key'])
            if key in result:
                raise ValueError('Duplicate decoded evidence key')
            result[key] = decode_evidence(entry['value'])
        return result
    if kind == 'float':
        return float.fromhex(value['hex'])
    if kind == 'date':
        return date.fromisoformat(value['iso'])
    raise ValueError(f'Unknown evidence encoding: {kind}')


def write_registry(result, path):
    """Persist every validation record; verify a complete typed round trip."""
    records = result['checks']
    envelope = {'codec': CODEC_VERSION, 'record_count': len(records),
                'result': encode_evidence(result)}
    payload = json.dumps(envelope, ensure_ascii=False, allow_nan=False,
                         separators=(',', ':'), sort_keys=True).encode('utf-8')
    restored = decode_evidence(json.loads(payload)['result'])
    if encode_evidence(restored) != encode_evidence(result):
        raise AssertionError('Evidence round trip changed values or types')
    if len(restored['checks']) != len(records):
        raise AssertionError('Validation records lost during serialization')
    target = Path(path)
    target.write_bytes(gzip.compress(payload, mtime=0) if target.suffix == '.gz' else payload)
    return len(payload)


def read_registry(path):
    target = Path(path)
    payload = target.read_bytes()
    if target.suffix == '.gz':
        payload = gzip.decompress(payload)
    envelope = json.loads(payload)
    if envelope['codec'] != CODEC_VERSION:
        raise ValueError('Unsupported registry codec')
    result = decode_evidence(envelope['result'])
    if len(result['checks']) != envelope['record_count']:
        raise ValueError('Registry record count mismatch')
    return result

def check(group, expected, actual, source, floating=False):
    ok = (expected is actual if expected is None or actual is None else
          math.isclose(expected, actual, rel_tol=1e-12, abs_tol=1e-14)) if floating else expected == actual
    checks.append({'record_id': len(checks)+1, 'group': group, 'expected': expected, 'actual': actual,
                   'status': 'PASS' if ok else 'FAIL', 'source': source})
    if not ok:
        write_registry({'checks':checks, 'status_counts':dict(Counter(r['status'] for r in checks))},
                       '/tmp/phase27_step2a_validation_failure.json')
        raise AssertionError(checks[-1])

def read(name):
    return list(csv.DictReader((BASE / name).open()))

def dims(r):
    return tuple(r[k] for k in ['scope','event_name','period_kind','reported_month','representation'])

def month_gap(a, b):
    return 12*(a.year-b.year)+a.month-b.month

def main():
    checks.clear()
    checksum_before = hashlib.sha256((BASE/'27_level_identity.csv').read_bytes()).hexdigest()
    raw = read('27_level_identity.csv')
    check('schema', COLS, list(raw[0]), 'CSV27')
    check('unique full keys', len(raw), len({tuple(r[k] for k in COLS[:-1]) for r in raw}), 'CSV27')
    rows = []
    for r in raw:
        r['m'] = json.loads(r['metrics_json'])
        check('row type domain', True, r['row_type'] in {'coverage','presence','parameter_quality',
              'numeric_quality','pair_frequency','mapping_summary','mapping_dependency','temporal_dependency'}, 'CSV27')
        check('scope domain', True, r['scope'] in {'event','core_normal_pool','selected_context_pool'}, 'CSV27')
        check('event domain / pool label', True, (r['event_name'] in EVENTS if r['scope']=='event' else
              r['event_name']=={'core_normal_pool':'__CORE_NORMAL_POOL__','selected_context_pool':'__SELECTED_CONTEXT_POOL__'}[r['scope']]), 'CSV27')
        check('period NULL role', True, (not r['reported_month'] if r['period_kind']=='all_period' else
              r['period_kind']=='month' and date.fromisoformat(r['reported_month']).day==1), 'CSV27')
        if r['reported_month']:
            check('reported monthly bounds', True, '2018-06-01'<=r['reported_month']<='2018-10-01', 'CSV27/09')
        rows.append(r)
    by = defaultdict(list)
    for r in rows:
        by[r['row_type']].append(r)
    for kind, n in [('coverage',9),('presence',36),('parameter_quality',18)]:
        check('fixed row count '+kind, n, len(by[kind]), 'SQL27 output grids')

    c = {r['event_name']:r['m']['counts'] for r in by['coverage']}
    inv = {r['event_name']:r for r in read('05_event_inventory.csv')}
    p13 = {(r['event_name'],r['parameter_key']):r for r in read('13_event_parameter_coverage.csv')
           if r['row_type']=='parameter' and r['event_name'] in EVENTS and r['parameter_key'] in ['level','level_name']}
    p14 = {(r['event_name'],r['storage_type']):r for r in read('14_numeric_parameter_quality.csv')
           if r['event_name'] in EVENTS and r['parameter_key']=='level'}
    check('expected baseline', 511802, sum(v['total_events'] for v in c.values()), 'CSV05/13/27')
    check('core baseline', 232218, sum(c[e]['total_events'] for e in CORE), 'CSV05/27')
    coverage_ratios = {'level_key_coverage':'level_key_events','name_key_coverage':'name_key_events',
        'joint_key_coverage':'joint_key_events','level_nonnull_coverage':'level_nonnull_events',
        'name_nonnull_coverage':'name_nonnull_events','joint_nonnull_coverage':'joint_nonnull_events',
        'valid_level_coverage':'valid_level_events','nonblank_name_coverage':'nonblank_name_events',
        'valid_name_coverage':'valid_name_events','joint_valid_coverage':'joint_valid_events'}
    for row in by['coverage']:
        e, m = row['event_name'], row['m']; v = c[e]; t=v['total_events']
        check('CSV05 event totals', int(inv[e]['event_count']), t, e)
        check('core flag', e in CORE, v['is_core_normal'], e)
        for key in ['level','name']:
            check('CSV13 individual key coverage', int(p13[e,'level' if key=='level' else 'level_name']['source_events_with_key']), v[key+'_key_events'], e)
        for name in ['valid_level_events','valid_name_events','joint_valid_events','joint_key_events',
                     'joint_nonnull_events','level_nonnull_events','name_nonnull_events','nonblank_name_events']:
            check('coverage integer bounds', True, type(v[name]) is int and 0<=v[name]<=t, e+':'+name)
        check('level hierarchy', True, v['joint_valid_events']<=v['valid_level_events']<=v['level_key_events']<=t, e)
        check('name hierarchy', True, v['joint_valid_events']<=v['valid_name_events']<=v['nonblank_name_events']<=v['name_key_events']<=t, e)
        check('non-null hierarchy', True, v['joint_nonnull_events']<=min(v['joint_key_events'],v['level_nonnull_events'],v['name_nonnull_events']), e)
        check('joint key marginal bounds', True, max(0,v['level_key_events']+v['name_key_events']-t)<=v['joint_key_events']<=min(v['level_key_events'],v['name_key_events']), e)
        for ratio, numerator in coverage_ratios.items():
            check('coverage rate formula', None if t==0 else v[numerator]/t, m[ratio], e+':'+ratio, floating=True)
        ps={r['direction']:r['m']['event_count'] for r in by['presence'] if r['event_name']==e}
        check('exclusive presence conservation',t,sum(ps.values()),e)
        check('presence both',v['joint_key_events'],ps['both'],e)
        check('presence level only',v['level_key_events']-ps['both'],ps['level_only'],e)
        check('presence name only',v['name_key_events']-ps['both'],ps['name_only'],e)
        check('presence neither',t-v['level_key_events']-v['name_key_events']+ps['both'],ps['neither'],e)
        check('existing no invalid dates',0,v['invalid_reported_date_events'],e+'/CSV09')

    q = {(r['event_name'],r['direction']):r['m'] for r in by['parameter_quality']}
    old_fields = ['total_source_events','source_events_with_key','source_events_with_repeated_key',
                  'parameter_record_count','non_null_string_count','non_null_int_count','non_null_float_count',
                  'non_null_double_count','all_null_value_count','multiple_type_value_count']
    for k, m in q.items():
        for old in old_fields:
            check('CSV13 exact parameter reconciliation', int(p13[k][old]), m['total_events' if old=='total_source_events' else old], str(k)+':'+old)
        for field in ['unexpected_type_records','empty_string_records','whitespace_only_records',
                      'trim_would_change_records','lower_would_change_records']:
            check('parameter counter bounds', True, type(m[field]) is int and 0<=m[field]<=m['parameter_record_count'],str(k)+':'+field)
        slot_sum=sum(m['non_null_'+s+'_count'] for s in ['string','int','float','double'])
        check('raw slot / NULL bounds', True, slot_sum>=m['parameter_record_count']-m['all_null_value_count'],str(k))

    numeric = {(r['event_name'],r['storage_type']):r['m'] for r in by['numeric_quality']}
    check('CSV14 populated slot grid', sorted(p14), sorted(numeric), 'CSV14/27 level-only')
    for k, m in numeric.items():
        for col in ['numeric_value_count','finite_value_count','negative_finite_count','zero_finite_count',
                    'fractional_finite_count','nan_count','infinity_count']:
            check('CSV14 exact numeric reconciliation',int(p14[k][col]),m[col],str(k)+':'+col)
        for col in ['min_finite_value','max_finite_value']:
            expected=None if p14[k][col]=='' else float(p14[k][col])
            check('CSV14 numeric extrema',expected,m[col],str(k)+':'+col,floating=True)
        check('finite partition',m['numeric_value_count'],m['finite_value_count']+m['nan_count']+m['infinity_count'],str(k))
        for col in ['negative_finite_count','zero_finite_count','level31_finite_count','fractional_finite_count']:
            check('numeric subset bounds',True,0<=m[col]<=m['finite_value_count'],str(k)+':'+col)
    for e in EVENTS:
        for storage,suffix in [('INT64','int'),('FLOAT','float'),('DOUBLE','double')]:
            check('raw parameter to numeric slot conservation', q[e,'level']['non_null_'+suffix+'_count'],
                  numeric.get((e,storage),{}).get('numeric_value_count',0), e+':'+storage)

    pairs=defaultdict(list)
    for r in by['pair_frequency']:
        pairs[dims(r)].append(r)
        check('positive pair frequency',True,type(r['m']['event_count']) is int and r['m']['event_count']>0,'CSV27 pair')
        check('pair date range',True,r['m']['first_reported_date']<=r['m']['last_reported_date'],'CSV27 pair')
        check('pair day bounds',True,1<=r['m']['reported_dates']<=114,'CSV27 pair')
        check('pair contributing event types',True,1<=r['m']['contributing_event_types']<=
              (1 if r['scope']=='event' else 6 if r['scope']=='core_normal_pool' else 9),'CSV27 pair')
        if r['period_kind']=='month':
            check('pair monthly dates',True,r['m']['first_reported_date'][:7]==r['reported_month'][:7]==r['m']['last_reported_date'][:7],'CSV27 pair')
        if r['representation']=='raw':
            raw_level=json.loads(r['level_key'])
            check('raw typed level key',True,raw_level['storage_type'] in ['INT64','FLOAT','DOUBLE'],'CSV27 pair')
        else:
            check('normalized integer token',str(int(r['level_key'])),r['level_key'],'CSV27 pair')
        check('nonblank exact name',True,bool(r['level_name'].strip()),'CSV27 pair')

    summaries={dims(r):r['m'] for r in by['mapping_summary']}
    check('summary population grid',sorted(pairs),sorted(summaries),'CSV27')
    recomputed_dependencies={}
    for d, ps in pairs.items():
        level_sets=defaultdict(set);name_sets=defaultdict(set)
        for r in ps:
            level_sets[r['level_key']].add(r['level_name']);name_sets[r['level_name']].add(r['level_key'])
        for r in ps:
            check('pair level-to-name cardinality',len(level_sets[r['level_key']]),r['m']['names_for_level'],str(d))
            check('pair name-to-level cardinality',len(name_sets[r['level_name']]),r['m']['levels_for_name'],str(d))
        mass=sum(r['m']['event_count'] for r in ps)
        expected={'joint_valid_events':mass,'distinct_levels':len(level_sets),'distinct_names':len(name_sets),'distinct_pairs':len(ps),
                  'ambiguous_levels':sum(len(v)>1 for v in level_sets.values()),'ambiguous_names':sum(len(v)>1 for v in name_sets.values()),
                  'events_affected_level_to_name':sum(r['m']['event_count'] for r in ps if len(level_sets[r['level_key']])>1),
                  'events_affected_name_to_level':sum(r['m']['event_count'] for r in ps if len(name_sets[r['level_name']])>1),
                  'events_affected_either':sum(r['m']['event_count'] for r in ps if len(level_sets[r['level_key']])>1 or len(name_sets[r['level_name']])>1),
                  'diagnostic_distinct_trimmed_names':len({r['level_name'].strip() for r in ps}),
                  'diagnostic_distinct_lower_trimmed_names':len({r['level_name'].strip().lower() for r in ps}),
                  'trim_would_change_events':sum(r['m']['event_count'] for r in ps if r['level_name']!=r['level_name'].strip()),
                  'lower_would_change_events':sum(r['m']['event_count'] for r in ps if r['level_name']!=r['level_name'].lower())}
        for k,v in expected.items():check('independent mapping summary',v,summaries[d][k],str(d)+':'+k)
        for direction, sets in [('level_to_name',level_sets),('name_to_level',name_sets)]:
            for determinant,values in sets.items():
                selected=[r for r in ps if r['level_key' if direction=='level_to_name' else 'level_name']==determinant]
                key=d+(direction, determinant if direction=='level_to_name' else '',determinant if direction=='name_to_level' else '')
                recomputed_dependencies[key]={'counterpart_count':len(values),'counterpart_set':sorted(values),
                  'affected_events':sum(r['m']['event_count'] for r in selected),'is_ambiguous':len(values)>1}
            check('dependency directional conservation',mass,sum(v['affected_events'] for k,v in recomputed_dependencies.items() if k[:5]==d and k[5]==direction),str(d)+direction)

    actual_dependencies={dims(r)+(r['direction'],r['level_key'],r['level_name']):r for r in by['mapping_dependency']}
    check('dependency full key grid',sorted(recomputed_dependencies),sorted(actual_dependencies),'CSV27')
    for key, expected in recomputed_dependencies.items():
        m=actual_dependencies[key]['m']
        for k in ['counterpart_count','affected_events','is_ambiguous']:
            check('independent dependency reconstruction',expected[k],m[k],str(key)+':'+k)
        check('exact counterpart set',expected['counterpart_set'],json.loads(m['counterpart_set']),str(key))

    for scope,e,period,month,rep in pairs:
        d=(scope,e,period,month,rep)
        if scope=='event' and period=='all_period':
            check('joint-valid pair conservation',c[e]['joint_valid_events'],summaries[d]['joint_valid_events'],str(d))
        other=(scope,e,period,month,'raw' if rep=='normalized' else 'normalized')
        check('raw-normalized equal population',summaries[d]['joint_valid_events'],summaries[other]['joint_valid_events'],str(d))
        if rep=='raw':
            normalized_counts=Counter()
            for r in pairs[d]:
                v=json.loads(r['level_key']);x=v['int_value'] if v['storage_type']=='INT64' else v['float_value'] if v['storage_type']=='FLOAT' else v['double_value']
                normalized_counts[str(int(x)),r['level_name']]+=r['m']['event_count']
            check('independent numeric normalization / exact names',dict(normalized_counts),
                  {(r['level_key'],r['level_name']):r['m']['event_count'] for r in pairs[other]},str(d))
        if period=='all_period':
            per_month=Counter()
            for key,rs in pairs.items():
                if key[0:2]==d[0:2] and key[2]=='month' and key[4]==rep:
                    for r in rs:per_month[r['level_key'],r['level_name']]+=r['m']['event_count']
            check('monthly to all-period pair conservation',
                  {(r['level_key'],r['level_name']):r['m']['event_count'] for r in pairs[d]},dict(per_month),str(d))
        if scope!='event':
            group_counts=Counter()
            for event_name in sorted(CORE) if scope=='core_normal_pool' else EVENTS:
                for r in pairs.get(('event',event_name,period,month,rep),[]):group_counts[r['level_key'],r['level_name']]+=r['m']['event_count']
            check('event to pool pair conservation',dict(group_counts),
                  {(r['level_key'],r['level_name']):r['m']['event_count'] for r in pairs[d]},str(d))

    monthly_groups=defaultdict(list)
    for r in by['mapping_dependency']:
        if r['period_kind']=='month':
            monthly_groups[r['scope'],r['event_name'],r['representation'],r['direction'],r['level_key'],r['level_name']].append(r)
    temporal={dims(r)+(r['direction'],r['level_key'],r['level_name']):r for r in by['temporal_dependency']}
    check('temporal monthly key grid', sorted(k for k in actual_dependencies if k[2]=='month'), sorted(temporal), 'CSV27')
    for group, rs in monthly_groups.items():
        previous=None
        for r in sorted(rs,key=lambda x:x['reported_month']):
            key=dims(r)+(r['direction'],r['level_key'],r['level_name']);m=temporal[key]['m']
            for f in ['counterpart_count','affected_events','counterpart_set']:
                check('temporal current dependency',r['m'][f],m[f],str(key)+':'+f)
            check('previous observed month',None if previous is None else previous['reported_month'],m['previous_observed_month'],str(key))
            check('previous observed counterpart set',None if previous is None else previous['m']['counterpart_set'],m['previous_counterpart_set'],str(key))
            check('observed set change flag',None if previous is None else r['m']['counterpart_set']!=previous['m']['counterpart_set'],m['changed_since_previous_observed_month'],str(key))
            check('calendar-gap distinction',None if previous is None else month_gap(date.fromisoformat(r['reported_month']),date.fromisoformat(previous['reported_month']))>1,m['has_unobserved_month_gap'],str(key))
            previous=r

    # Verify consequential analytical claims using exported aggregates only.
    raw_joint_types = sorted({json.loads(r['level_key'])['storage_type']
                              for r in by['pair_frequency'] if r['representation']=='raw'})
    check('observed joint-valid storage support', ['DOUBLE'], raw_joint_types, 'CSV27 raw pair keys')
    all_pairs = [r for r in by['pair_frequency'] if r['scope']=='selected_context_pool'
                 and r['period_kind']=='all_period' and r['representation']=='raw']
    joint_by_type = Counter()
    for r in all_pairs:
        joint_by_type[json.loads(r['level_key'])['storage_type']] += r['m']['event_count']
    check('INT64 joint-valid population absent', 0, joint_by_type['INT64'], 'CSV27 raw pairs')
    check('all DOUBLE joint mass', sum(v['joint_valid_events'] for v in c.values()),
          joint_by_type['DOUBLE'], 'CSV27 coverage / raw pairs')
    for e in EVENTS:
        event_pairs=[r for r in by['pair_frequency'] if r['scope']=='event' and r['event_name']==e
                     and r['period_kind']=='all_period' and r['representation']=='raw']
        event_joint=Counter()
        for r in event_pairs:
            event_joint[json.loads(r['level_key'])['storage_type']] += r['m']['event_count']
        check('DOUBLE-only per-event joint mass', c[e]['joint_valid_events'],
              event_joint['DOUBLE'], e+'/CSV27')
        for coverage_field, numeric_field in [('valid_zero_level_events','zero_finite_count'),
                                                ('valid_level31_events','level31_finite_count'),
                                                ('valid_negative_level_events','negative_finite_count')]:
            check('raw numeric to valid level anomaly conservation',
                  sum(m[numeric_field] for (event_name, _),m in numeric.items() if event_name==e),
                  c[e][coverage_field], e+'/CSV27:'+coverage_field)
        # All existing level-bearing rows are technically valid; therefore the
        # difference is missing-name mass, not an unmeasured invalid-level group.
        check('level-bearing technical coverage', c[e]['level_key_events'], c[e]['valid_level_events'], e+'/CSV27')
        excluded_double=q[e,'level']['non_null_double_count']-event_joint['DOUBLE']
        excluded_int=q[e,'level']['non_null_int_count']-event_joint['INT64']
        check('missing-name numeric storage conservation',
              c[e]['level_key_events']-c[e]['joint_key_events'], excluded_double+excluded_int, e+'/CSV13/27')
        check('present name is technically valid', c[e]['name_key_events'], c[e]['valid_name_events'], e+'/CSV27')
    for r in by['parameter_quality']:
        for field in ['source_events_with_repeated_key','all_null_value_count','multiple_type_value_count',
                      'unexpected_type_records','empty_string_records','whitespace_only_records',
                      'trim_would_change_records','lower_would_change_records']:
            check('observed zero technical anomaly',0,r['m'][field],r['event_name']+':'+r['direction']+':'+field)
    for r in by['pair_frequency']:
        if r['representation']=='normalized':
            check('observed exact label correspondence','level_'+r['level_key'],r['level_name'],'CSV27 normalized pair')
    check('CSV27 checksum invariant', checksum_before,
          hashlib.sha256((BASE/'27_level_identity.csv').read_bytes()).hexdigest(), 'CSV27 before/after offline calculations')

    # Coverage states are explicit registry records, separate from assertions.
    for group, expected, actual, source in [
        ('independent source-event grain preservation', 'independent raw event reconstruction',
         'SQL construction and aggregate conservation only; no local raw source rows', 'CSV27 / source access restriction'),
        ('level identity on missing-name records', 'validated names linked to all recorded numeric levels',
         'no name exists on excluded records; joint-valid mapping cannot supply missing identity', 'CSV13/27'),
        ('within-INT64 level-by-name mapping', 'joint-valid INT64 name pairs',
         'no such pairs in CSV27; numeric marginal coverage does not establish missing names', 'CSV14/27'),
        ('full excluded-level distribution', 'exact level-by-storage histogram on missing-name records',
         'only marginal counts, extrema, selected anomaly counts and joint-valid pairs exist; full histogram and five unnamed DOUBLE completion levels unavailable', 'CSV13/14/27'),
        ('within-month exact mapping chronology', 'event/day-level mapping change times',
         'monthly aggregates have no event sequence or exact change chronology', 'CSV27'),
        ('unobserved calendar-month counterpart sets', 'counterpart sets for absent level/event months',
         'previous-observed-month comparison does not populate missing calendar months', 'CSV27'),
        ('global level or attempt identity', 'instrumentation-backed global content/attempt identity',
         'conditional recorded mapping only; no attempt identifiers or semantic ground truth', 'CSV27 / funnel methodology'),
        ('capture representativeness and missingness mechanism', 'validated event capture and missing-at-random mechanism',
         'unknown sampling/obfuscation; storage association does not establish cause', 'CSV05/13/14/27'),
        ('user/version composition of mapping coverage', 'joint identity/type/name distributions by user/version',
         'these dimensions are absent from aggregate SQL27 export', 'CSV27')]:
        checks.append({'record_id':len(checks)+1, 'group':group, 'expected':expected,
                       'actual':actual, 'status':'NOT VERIFIED', 'source':source})
    for group, actual, source in [
        ('empirical empty whole-event joint-valid population',
         'all nine event types have nonempty joint-valid all-period populations; empty handling remains synthetic', 'CSV27'),
        ('empirical INT64 joint-valid functional dependency',
         'INT64 joint-valid population is empty; no empirical FD percentage or zero-ambiguity assertion applies', 'CSV27 raw pairs'),
        ('counterpart change on first observed month',
         'no previous observation; change flag must be NULL, not a measured unchanged set', 'CSV27'),
        ('approximate quantile reconciliation',
         'SQL27 exports no approximate numeric quantiles; counts and extrema are reconciled', 'SQL14/27')]:
        checks.append({'record_id':len(checks)+1, 'group':group, 'expected':'applicable empirical comparison',
                       'actual':actual, 'status':'NOT APPLICABLE', 'source':source})

    # Descriptive evidence tables, never promoted to raw event membership validation.
    all_period=[r for r in by['mapping_summary'] if r['period_kind']=='all_period']
    result={'assertions':sum(r['status'] in ['PASS','FAIL'] for r in checks),
            'fail':sum(r['status']=='FAIL' for r in checks),
            'status_counts':{status:sum(r['status']==status for r in checks)
                         for status in ['PASS','FAIL','NOT VERIFIED','NOT APPLICABLE']},'groups':dict(Counter(c['group'] for c in checks)),
            'row_counts':dict(Counter(r['row_type'] for r in rows)), 'total_output_rows':len(rows),
            'result_sha256':hashlib.sha256((BASE/'27_level_identity.csv').read_bytes()).hexdigest(),
            'coverage':{r['event_name']:r['m'] for r in by['coverage']},
            'presence':{e:{r['direction']:r['m']['event_count'] for r in by['presence'] if r['event_name']==e} for e in EVENTS},
            'mapping_all_period':[dict(scope=r['scope'],event_name=r['event_name'],representation=r['representation'],metrics=r['m']) for r in all_period],
            'temporal_first_observations':sum(r['m']['previous_observed_month'] is None for r in by['temporal_dependency']),
            'temporal_comparisons':sum(r['m']['previous_observed_month'] is not None for r in by['temporal_dependency']),
            'temporal_changes':sum(r['m']['changed_since_previous_observed_month'] is True for r in by['temporal_dependency']),
            'temporal_gap_rows':[dict(event_name=r['event_name'],representation=r['representation'],direction=r['direction'],
                                      level_key=r['level_key'],level_name=r['level_name'],reported_month=r['reported_month'],metrics=r['m'])
                                 for r in by['temporal_dependency'] if r['m']['has_unobserved_month_gap']],
            'checks':checks}
    result['source_sha256'] = {name:hashlib.sha256((BASE/name).read_bytes()).hexdigest()
                               for name in ['05_event_inventory.csv','09_daily_data_quality.csv',
                                            '13_event_parameter_coverage.csv','14_numeric_parameter_quality.csv','27_level_identity.csv']}
    result['checksum_before'] = checksum_before
    result['checksum_after'] = hashlib.sha256((BASE/'27_level_identity.csv').read_bytes()).hexdigest()
    if result['checksum_before'] != result['checksum_after']:
        raise AssertionError('CSV27 changed during offline processing')
    write_registry(result, '/tmp/phase27_step2a_validation.json')
    write_registry(result, 'notes/phase2_level_identity_validation_registry.json.gz')
    verified = read_registry('notes/phase2_level_identity_validation_registry.json.gz')
    if len(verified['checks']) != len(checks):
        raise AssertionError('Registry verification lost validation records')
    print(json.dumps({k:result[k] for k in ['assertions','fail','status_counts','groups','row_counts','total_output_rows',
                                         'temporal_first_observations','temporal_comparisons','temporal_changes']},indent=2))


if __name__ == '__main__':
    main()
