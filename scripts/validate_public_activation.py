"""Reproduce public aggregate arithmetic/integrity only; no cloud or private evidence."""
import csv
import hashlib
import json
import math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def validate():
    evidence=json.loads((ROOT/'notes/phase2_activation_public_evidence.json').read_text())
    checks=[]
    def check(name,value):
        if not value: raise AssertionError(name)
        checks.append(name)
    def close(a,b):return math.isclose(float(a),float(b),rel_tol=1e-12,abs_tol=1e-14)
    def rows(name):
        with (ROOT/'data/processed/phase2'/name).open() as f:return list(csv.DictReader(f))
    for name,digest in evidence['published_file_hashes'].items():
        check('hash '+name,hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest)
    r29=rows('29_recorded_open_activation.csv');check('two SQL29 horizons',[int(r['window_hours']) for r in r29]==[24,168])
    for r in r29:
        N,A,D=(int(r[k]) for k in ['eligible_users','activated_users','no_recorded_activation_users'])
        check('SQL29 population partition '+r['window_hours'],int(r['selected_identified_users'])==sum(int(r[k]) for k in ['users_without_open','users_with_invalid_open_excluded','outside_boundary_users','immature_users','eligible_users']))
        check('SQL29 first-open reconciliation '+r['window_hours'],int(r['selected_identified_users'])-int(r['users_without_open'])==evidence['sql29']['first_open_ids'])
        check('SQL29 rates '+r['window_hours'],N==A+D and close(r['activation_rate'],A/N) and close(r['drop_off_rate'],D/N))
        check('public extreme observations omitted '+r['window_hours'],'activation_seconds_min' not in r and 'activation_seconds_max' not in r)
    rs=rows('30_common_population_activation.csv');by={r['stratum']:r for r in rs};a=by['all'];e=by['recorded_earlier_gameplay'];n=by['no_recorded_earlier_gameplay']
    check('declared strata',len(rs)==3 and set(by)=={'all','recorded_earlier_gameplay','no_recorded_earlier_gameplay'})
    check('SQL29 common population/earlier-G',int(a['eligible_users'])==int(r29[1]['eligible_users'])==3921 and int(e['eligible_users'])==int(r29[1]['earlier_gameplay_users'])==1870 and int(n['eligible_users'])==2051)
    count_keys=['eligible_users','activated_24h_users','activated_7d_users','incremental_24h_to_7d_users','nesting_violation_users','no_activation_24h_users','no_activation_7d_users']
    check('strata additive counters',all(int(a[k])==int(e[k])+int(n[k]) for k in count_keys))
    derived={r['stratum']:r for r in rows('30_common_population_activation_derived.csv')}
    for name,r in by.items():
        N,A,B,I=(int(r[k]) for k in ['eligible_users','activated_24h_users','activated_7d_users','incremental_24h_to_7d_users'])
        check(name+' nested sets',0<=A<=B<=N and I==B-A and int(r['nesting_violation_users'])==0)
        check(name+' denominators/rates',int(r['no_activation_24h_users'])==N-A and int(r['no_activation_7d_users'])==N-B and close(r['activation_24h_rate'],A/N) and close(r['activation_7d_rate'],B/N) and close(r['drop_off_24h_rate'],(N-A)/N) and close(r['drop_off_7d_rate'],(N-B)/N) and close(r['activation_gain_percentage_points'],100*I/N))
        d=derived[name]
        check(name+' derived gains',int(d['absolute_incremental_users'])==I and close(d['absolute_gain_percentage_points'],100*I/N) and close(d['relative_gain_fraction'],I/A) and close(d['conditional_late_activation_fraction'],I/(N-A)))
        for w,limit in [('24h',86400),('7d',604800)]:
            v=[float(r[f'delay_{w}_{q}_seconds']) for q in ['median','p75','p90','p95']]
            check(name+w+' quantile bounds',all(math.isfinite(x) for x in v) and 0<v[0]<=v[1]<=v[2]<=v[3]<limit)
    check('SQL31 blocked/no result',evidence['sql31']['status']=='COST-BLOCKED' and evidence['sql31']['analytical_execution'] is False and evidence['sql31']['original_estimated_bytes']==evidence['sql31']['revised_estimated_bytes']>evidence['sql31']['cap_bytes'] and not list((ROOT/'data/processed/phase2').glob('31*.csv')))
    return {'status':'PASS','checks_passed':len(checks),'scope':'Published aggregate arithmetic/integrity only; no independent chronology, private registry validation or source snapshot proof.'}
if __name__=='__main__':print(json.dumps(validate()))
