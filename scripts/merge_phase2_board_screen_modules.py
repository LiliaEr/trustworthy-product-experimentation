"""Pure offline SQL28A-D contract assembly; no I/O or BigQuery calls.

Input: module letter -> aggregate rows with original13-column outer schema.
This helper cannot make blocked/missing modules complete and never fills values.
"""
import json
from collections import defaultdict

COLUMNS = ['row_type','family','scope','event_name','period_kind','reported_month',
           'representation','entity_kind','direction','entity_key','counterpart_key','bucket','metrics_json']
SHARED = {'coverage','relation_pair','relation_summary','global_dependency','global_temporal'}
A_ONLY = {'presence','parameter_quality','numeric_quality'}
ENTITY = {'entity_value','entity_summary','user_entity_hist'}
D_ONLY = {'user_dependency_hist','user_temporal_hist'}
D_PATHS = {
    'coverage': {('counts','identified_users'),('counts','invalid_user_events')},
    'relation_pair': {('distinct_users',),('unidentified_events',)},
    'relation_summary': {('unidentified_events',)},
    'global_dependency': {('distinct_users',)},
    'global_temporal': {('distinct_users',)},
}


def expected_modules(row):
    kind = row['row_type']
    if kind in SHARED:
        return {'A','D'}
    if kind in A_ONLY:
        return {'A'}
    if kind in D_ONLY:
        return {'D'}
    if kind in ENTITY:
        if row['entity_kind'] == 'board':
            return {'B'}
        if row['entity_kind'] == 'screen_id':
            return {'C'}
        raise ValueError('Unknown entity ownership')
    raise ValueError('Unknown original row type')


def leaf_paths(value, prefix=()):
    if isinstance(value, dict):
        return {p for key, child in value.items() for p in leaf_paths(child, prefix+(key,))}
    return {prefix}


def deep_merge(left, right):
    result = dict(left)
    for key, value in right.items():
        if key not in result:
            result[key] = value
        elif isinstance(result[key],dict) and isinstance(value,dict):
            result[key] = deep_merge(result[key],value)
        elif type(result[key]) is not type(value) or result[key] != value:
            raise ValueError(f'Conflicting aggregate evidence: {key}')
    return result


def reject_private_fields(value):
    if isinstance(value,dict):
        for key, child in value.items():
            if key in {'user_key','user_pseudo_id','hashed_user_id','user_history'}:
                raise ValueError('Private user field in public aggregate')
            reject_private_fields(child)
    elif isinstance(value,list):
        for child in value:
            reject_private_fields(child)


def merge_rows(modules):
    """Strict NULL-aware key join + disjoint JSON-field merge, never summation."""
    grouped = defaultdict(dict)
    templates = {}
    for module, rows in modules.items():
        if module not in {'A','B','C','D'}:
            raise ValueError('Unknown module')
        for row in rows:
            if set(row) != set(COLUMNS):
                raise ValueError('Unexpected outer schema')
            if module not in expected_modules(row):
                raise ValueError('Wrong module ownership')
            key = tuple(row[name] for name in COLUMNS[:-1])
            if module in grouped[key]:
                raise ValueError('Duplicate key inside module')
            metrics = json.loads(row['metrics_json'])
            reject_private_fields(metrics)
            if row['row_type'] in SHARED:
                paths = leaf_paths(metrics)
                if module=='D' and paths != D_PATHS[row['row_type']]:
                    raise ValueError('Incomplete or extra deferred fields')
                if module=='A' and paths & D_PATHS[row['row_type']]:
                    raise ValueError('User fields cannot be zero-filled by A')
            grouped[key][module] = metrics
            templates[key] = row
    result = []
    for key, fragments in grouped.items():
        row = templates[key]
        if set(fragments) != expected_modules(row):
            raise ValueError('Missing module: no partial result is complete')
        metrics = {}
        for module in sorted(fragments):
            metrics = deep_merge(metrics,fragments[module])
        output = {name:row[name] for name in COLUMNS[:-1]}
        output['metrics_json'] = json.dumps(metrics,ensure_ascii=False,allow_nan=False,sort_keys=True)
        result.append(output)
    return result
