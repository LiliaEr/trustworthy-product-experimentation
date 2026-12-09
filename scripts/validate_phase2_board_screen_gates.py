"""Pure offline gate primitives for future SQL28A validation.

No cloud client, SQL execution or file/export IO. These helpers are NOT a complete
SQL28A CSV/schema validator. Callers must validate row keys, contexts, baselines
and source receipts as specified in the preparation note before using them.
"""
from collections import Counter, defaultdict
from decimal import Decimal, InvalidOperation
import json


def record(expected, actual, status, source):
    return dict(expected=expected, actual=actual, status=status, source=source)


def population_gate(individual, joint, *, source):
    """Requires joint to be a known subset of EACH individual, not mere marginals."""
    actual = dict(individual=individual, joint=joint)
    if (not individual or type(joint) is not int or joint < 0
            or any(type(n) is not int or n < 0 for n in individual)):
        return record('nonnegative exact counts with known subset relation', actual,
                      'NOT VERIFIED', source)
    if joint > min(individual):
        return record('joint <= every individual', actual, 'FAIL', source)
    if any(n != joint for n in individual):
        return record('all individual counts equal joint', actual, 'FAIL', source)
    return record('equal nonempty populations', actual,
                  'PASS' if joint else 'NOT APPLICABLE', source)


def zero_gate(counts, denominator, *, source):
    if (type(denominator) is not int or denominator < 0 or not counts
            or any(type(n) is not int or n < 0 for n in counts.values())):
        return record('all required counters present and zero', counts,
                      'NOT VERIFIED', source)
    if any(counts.values()):
        return record('all required counters zero', counts, 'FAIL', source)
    return record('zero counters on nonempty population', counts,
                  'PASS' if denominator else 'NOT APPLICABLE', source)


def functional_dependency(pairs, *, source):
    """Pairs are actual determinant/counterpart values in ONE validated context."""
    sets = defaultdict(set)
    missing = 0
    for determinant, counterpart in pairs:
        if determinant is None or counterpart is None:
            missing += 1
        else:
            sets[determinant].add(counterpart)
    ambiguous = {key: sorted(values) for key, values in sets.items() if len(values) > 1}
    actual = dict(determinants=len(sets), ambiguous=ambiguous, missing=missing)
    status = ('FAIL' if missing or ambiguous else 'PASS' if sets else 'NOT APPLICABLE')
    return record('one non-null counterpart per observed determinant', actual, status, source)


def normalize_raw_screen(raw):
    """Decode BigQuery typed raw JSON without binary-float/INT64 precision loss."""
    def no_constant(value):
        raise ValueError('Nonfinite JSON constant: ' + value)
    data = json.loads(raw, parse_float=Decimal, parse_int=Decimal,
                      parse_constant=no_constant)
    if not isinstance(data, dict) or set(data) != {
            'storage_type', 'int_value', 'float_value', 'double_value'}:
        raise ValueError('Unexpected raw screen schema')
    tag = data['storage_type']
    slots = {'INT64': 'int_value', 'FLOAT': 'float_value', 'DOUBLE': 'double_value'}
    if tag not in slots:
        raise ValueError('Unexpected storage type')
    chosen = slots[tag]
    if data[chosen] is None or any(data[k] is not None for k in slots.values() if k != chosen):
        raise ValueError('Missing/conflicting slots')
    x = data[chosen]
    if not isinstance(x, (str, Decimal)):
        raise ValueError('Unexpected numeric value')
    try:
        x = Decimal(x)
    except InvalidOperation as exc:
        raise ValueError('Invalid numeric value') from exc
    if not x.is_finite() or x != x.to_integral_value():
        raise ValueError('Nonfinite/fractional value')
    n = int(x)
    if not -(2**63) <= n <= 2**63-1 or (tag != 'INT64' and abs(n) > 2**53-1):
        raise ValueError('Unsafe numeric value')
    return str(n)


def bridge_gate(raw_pairs, normalized_pairs, *, source):
    """Compare exact weighted pair mass, ONE context/relation; tuples ID, peer, n.

    Callers orient board_screen as screen->board first. Distinct reported dates
    are NOT additive across collapsed raw keys and are not compared by summing.
    """
    def mass(rows, raw=False):
        out = Counter()
        for screen, peer, count in rows:
            if type(count) is not int or count <= 0 or peer is None:
                raise ValueError('Invalid aggregate pair')
            out[normalize_raw_screen(screen) if raw else screen, peer] += count
        return out
    expected, actual = mass(raw_pairs, True), mass(normalized_pairs)
    return record(sorted(expected.items()), sorted(actual.items()),
                  'PASS' if expected == actual and expected else
                  'NOT APPLICABLE' if not expected and not actual else 'FAIL', source)


def exact_lookup_join(events, lookup_pairs):
    """Reference left-lookup with strict unique keys and no unmatched events.

    Private synthetic/internal records only; not an export function. Exact
    duplicate lookup rows are also rejected, because a SQL JOIN multiplies them.
    """
    lookup = {}
    for key, value in lookup_pairs:
        if key in lookup or key is None or value is None:
            raise ValueError('Nonunique/null lookup key or counterpart')
        lookup[key] = value
    result = []
    for event in events:
        key = event['screen']
        if key not in lookup:
            raise ValueError('Unmatched source event')
        result.append(dict(event, counterpart=lookup[key]))
    if len(result) != len(events):
        raise AssertionError('Event grain changed')
    return result


def compare_source_metadata(before, after, *, source):
    """Metadata equality is NEVER promoted to proof of a shared data snapshot."""
    required = {'id', 'etag', 'lastModifiedTime', 'schema', 'type', 'location',
                'numRows', 'numBytes', 'creationTime'}
    if (not before or not after or any(not required <= set(item)
            for manifest in (before, after) for item in manifest.values())):
        return record('complete pre/post manifests', dict(before=before, after=after),
                      'NOT VERIFIED', source)
    same = before == after
    return record('same pinned data version; metadata equality alone insufficient',
                  dict(metadata_equal=same, before=before, after=after),
                  'NOT VERIFIED' if same else 'FAIL', source)
