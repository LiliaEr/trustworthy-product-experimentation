"""Complete offline SQL28A contract/reconciliation validator; no network imports.

CLI writes lossless expected/actual registry and aggregate summary. Never runs SQL.
Technical checks and empirical G gates have separate status counts.
"""
import csv
import gzip
import hashlib
import json
import math
import re
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

from scripts.merge_phase2_board_screen_modules import COLUMNS, reject_private_fields
from scripts.validate_phase2_board_screen_gates import normalize_raw_screen
from scripts.validate_phase2_level_identity import encode_evidence, decode_evidence

BQ_TYPES = ['STRING']*5+['DATE']+['STRING']*5+['INTEGER','STRING']
CONTEXT = ['family','scope','event_name','period_kind','reported_month']
MONTHS = ['2018-06-01','2018-07-01','2018-08-01','2018-09-01','2018-10-01']
BASE_COUNTS = ['total_events','invalid_date_events']
for prefix in ['board','screen_id','screen_class','screen_class_joint','board_screen_joint','triple_joint']:
    BASE_COUNTS += [prefix+'_'+suffix+'_events' for suffix in
                    (['key','nonnull','valid'])]
RATIOS = [x+'_coverage' for x in BASE_COUNTS if x not in ['total_events','invalid_date_events']]
PQ = ['total_events','parameter_record_count','source_events_with_key','source_events_with_repeated_key',
      'source_events_nonnull','technically_valid_events','non_null_string_count','non_null_int_count',
      'non_null_float_count','non_null_double_count','all_null_value_count','multiple_type_value_count',
      'unexpected_type_records','empty_string_records','whitespace_only_records','trim_would_change_records',
      'lower_would_change_records']
NQ = ['numeric_value_count','finite_count','nan_count','infinity_count','fractional_count','negative_count',
      'zero_count','unsafe_float_range_count','min_finite','max_finite','exact_int_min','exact_int_max']
PAIR = ['event_count','reported_dates','rights_per_left','lefts_per_right']
SUMMARY = ['joint_valid_events','distinct_pairs','distinct_left','distinct_right','ambiguous_left',
           'ambiguous_right','events_affected_left','events_affected_right','events_affected_either']
TEMP = ['counterpart_count','event_count','previous_observed_month','added_counterparts','removed_counterparts',
        'observed_set_changed','unobserved_month_gap']
SCHEMAS = {'coverage': ['counts']+RATIOS, 'presence':['event_count'],
           'parameter_quality':CONTEXT+['parameter_key']+PQ,
           'numeric_quality':CONTEXT+['storage_type']+NQ,
           'relation_pair':PAIR, 'relation_summary':CONTEXT+['representation','relation']+SUMMARY,
           'global_dependency':['counterpart_count','event_count'], 'global_temporal':TEMP}
NULL_KEYS = ['direction','entity_key','counterpart_key','bucket','reported_month']


def integer(x):
    if type(x) is int:
        return x
    if type(x) is str and re.fullmatch(r'-?(0|[1-9][0-9]*)', x):
        return int(x)
    raise ValueError(f'Not an exact integer: {x!r}')


def catalog_from_sql():
    sql = Path('sql/phase2/28a_board_screen_identity.sql').read_text()
    return dict(re.findall(r"STRUCT\('([^']+)'(?: AS source_event_name)?, '([^']+)'(?: AS family)?\)",
                           sql.split('source_events AS (')[0]))


class Validator:
    def __init__(self):
        self.checks = []

    def add(self, name, expected, actual, *, kind='technical', status=None, source='CSV28A'):
        if status is None:
            status = 'PASS' if expected == actual else 'FAIL'
        self.checks.append(dict(name=name, expected=expected, actual=actual,
                                status=status, kind=kind, source=source))

    def equal(self, name, expected, actual, source='CSV28A'):
        self.add(name, expected, actual, source=source)

    def gate(self, name, passed, actual, *, applicable=True, source='CSV28A'):
        self.add(name, 'predicate true on nonempty applicable population', actual, kind='empirical',
                 status=('NOT APPLICABLE' if not applicable else 'PASS' if passed else 'FAIL'), source=source)

    def unknown(self, name, reason):
        self.add(name, 'verified evidence', reason, kind='empirical', status='NOT VERIFIED')

    def validate(self, rows, catalog, baseline, inventory, *, metadata_only=False):
        index = {}; bytype = defaultdict(dict)
        for number, row in enumerate(rows, 2):
            src = f'CSV28A row {number}'
            try:
                if set(row) != set(COLUMNS): raise ValueError('Outer schema')
                row = dict(row)
                for key in NULL_KEYS:
                    if row[key] == '': row[key] = None
                for key in COLUMNS[:-1]:
                    if row[key] is not None and type(row[key]) is not str:
                        raise ValueError('Unexpected outer value type')
                key = tuple(row[c] for c in COLUMNS[:-1])
                if key in index: raise ValueError('Duplicate NULL-aware key')
                kind = row['row_type']
                if kind not in SCHEMAS: raise ValueError('Unknown A row type')
                if row['bucket'] is not None: raise ValueError('A bucket must be NULL')
                family, scope, event, period, month = (row[c] for c in CONTEXT)
                if scope not in ['event','family'] or family not in set(catalog.values()):
                    raise ValueError('Invalid family/scope')
                if (scope == 'event' and catalog.get(event) != family or
                        scope == 'family' and event != '__'+family.upper()+'__'):
                    raise ValueError('Invalid event context')
                if not ((period == 'all_period' and month is None) or
                        (period == 'month' and month in MONTHS)):
                    raise ValueError('Invalid period/NULL semantics')
                data = json.loads(row['metrics_json'])
                reject_private_fields(data)
                if set(data) != set(SCHEMAS[kind]): raise ValueError('JSON field schema')
                for c in CONTEXT:
                    if c in data and data[c] != row[c]: raise ValueError('Embedded context differs')
                entity = row['entity_kind']; rep = row['representation']
                if kind in ['coverage','presence','parameter_quality','numeric_quality']:
                    if rep != 'not_applicable': raise ValueError('Invalid representation')
                elif rep not in ['raw','normalized']: raise ValueError('Invalid representation')
                if kind == 'coverage':
                    if entity != 'not_applicable' or any(row[c] is not None for c in ['direction','entity_key','counterpart_key']):
                        raise ValueError('Coverage keys')
                    counts = data['counts']
                    if set(counts) != set(CONTEXT+BASE_COUNTS): raise ValueError('Coverage counts schema')
                    for c in CONTEXT:
                        if counts[c] != row[c]: raise ValueError('Counts context')
                    for field in BASE_COUNTS:
                        x = counts[field]
                        board = field.startswith(('board_','triple_'))
                        if board and family != 'quickplay':
                            if x is not None: raise ValueError('Non-Quickplay board must be NULL')
                        else:
                            counts[field] = integer(x)
                            if counts[field] < 0: raise ValueError('Negative event count')
                    for field in RATIOS:
                        x = data[field]
                        if x is not None and (type(x) not in [int,float] or not math.isfinite(x) or not 0 <= x <= 1):
                            raise ValueError('Ratio type/range')
                else:
                    if kind in ['parameter_quality','numeric_quality','relation_summary']:
                        field = {'parameter_quality':'parameter_key','numeric_quality':'storage_type','relation_summary':'relation'}[kind]
                        if data[field] != (row['direction'] if kind == 'numeric_quality' else entity):
                            raise ValueError('Embedded entity/type')
                    if kind == 'parameter_quality' and entity not in ['board','firebase_screen_id','firebase_screen_class']:
                        raise ValueError('Unknown parameter')
                    if kind == 'parameter_quality' and entity == 'board' and family != 'quickplay':
                        raise ValueError('Board outside Quickplay')
                    if kind == 'numeric_quality' and (entity != 'screen_id' or row['direction'] not in ['INT64','FLOAT','DOUBLE']):
                        raise ValueError('Numeric quality key')
                    if kind in ['presence','relation_pair','relation_summary','global_dependency','global_temporal']:
                        if entity not in (['screen_class','board_screen','board_screen_class'] if kind=='presence' else ['screen_class','board_screen']):
                            raise ValueError('Invalid relation')
                        if entity != 'screen_class' and family != 'quickplay': raise ValueError('Board relation outside Quickplay')
                    if kind == 'presence':
                        n = 3 if entity == 'board_screen_class' else 2
                        if row['direction'] not in [f'{i:0{n}b}' for i in range(2**n)]: raise ValueError('Invalid presence category')
                    elif kind in ['global_dependency','global_temporal']:
                        if row['direction'] not in ['left_to_right','right_to_left'] or not row['entity_key'] or row['counterpart_key'] is not None:
                            raise ValueError('Dependency keys')
                    elif kind != 'numeric_quality' and row['direction'] is not None:
                        raise ValueError('Unexpected direction')
                    if kind == 'relation_pair' and (not row['entity_key'] or not row['counterpart_key']): raise ValueError('Null pair key')
                    if kind not in ['relation_pair','global_dependency','global_temporal'] and any(row[c] is not None for c in ['entity_key','counterpart_key']):
                        raise ValueError('Unexpected entity value key')
                    counts = PQ if kind=='parameter_quality' else (NQ[:-4] if kind=='numeric_quality' else
                             PAIR if kind=='relation_pair' else SUMMARY if kind=='relation_summary' else
                             ['event_count'] if kind=='presence' else ['counterpart_count','event_count'])
                    for field in counts:
                        data[field] = integer(data[field])
                        if data[field] < 0: raise ValueError('Negative count')
                    if kind == 'numeric_quality':
                        for field in ['exact_int_min','exact_int_max']:
                            if data[field] is not None: data[field] = integer(data[field])
                        for field in ['min_finite','max_finite']:
                            if data[field] is not None and (type(data[field]) not in [int,float] or not math.isfinite(data[field])):
                                raise ValueError('Numeric extrema')
                        if row['direction'] != 'INT64' and any(data[c] is not None for c in ['exact_int_min','exact_int_max']):
                            raise ValueError('Unexpected exact INT extrema')
                    if kind == 'global_temporal':
                        if period != 'month': raise ValueError('Temporal period')
                        for field in ['added_counterparts','removed_counterparts']:
                            if data[field] is not None:
                                data[field] = integer(data[field])
                                if data[field] < 0: raise ValueError('Negative changes')
                        for field in ['observed_set_changed','unobserved_month_gap']:
                            if data[field] is not None and type(data[field]) is not bool: raise ValueError('Temporal boolean')
                        if data['previous_observed_month'] is not None and data['previous_observed_month'] not in MONTHS:
                            raise ValueError('Previous month')
                index[key] = (row,data); bytype[kind][key] = (row,data)
                self.add('schema/types/privacy/key', True, True, source=src)
            except (ValueError,TypeError,KeyError,AttributeError) as exc:
                self.add('schema/types/privacy/key', 'valid unique row', str(exc), source=src)
        if any(c['status']=='FAIL' for c in self.checks):
            return self.finish(bytype, {})
        contexts = {(fam,scope,event,period,month) for fam,scope,event in
                    [(f,'event',e) for e,f in catalog.items()]+[(f,'family','__'+f.upper()+'__') for f in set(catalog.values())]
                    for period,month in [('all_period',None)]+[('month',m) for m in MONTHS]}
        coverage = {tuple(r[c] for c in CONTEXT):d for r,d in bytype['coverage'].values()}
        self.equal('coverage context completeness',contexts,set(coverage))
        if set(coverage) != contexts: return self.finish(bytype,{})
        pq = {}; pairs = defaultdict(dict); summaries={}; deps={}; temporals={}; num={}; pres=defaultdict(dict)
        for kind, values in bytype.items():
            for r,d in values.values():
                ctx=tuple(r[c] for c in CONTEXT); rel=r['entity_kind'];rep=r['representation']
                if kind=='parameter_quality':pq[ctx,rel]=d
                if kind=='presence':pres[ctx,rel][r['direction']]=d['event_count']
                if kind=='numeric_quality':num[ctx,r['direction']]=d
                if kind=='relation_pair':pairs[ctx,rep,rel][r['entity_key'],r['counterpart_key']]=d
                if kind=='relation_summary':summaries[ctx,rep,rel]=d
                if kind=='global_dependency':deps[ctx,rep,rel,r['direction'],r['entity_key']]=d
                if kind=='global_temporal':temporals[ctx,rep,rel,r['direction'],r['entity_key']]=d
        for ctx, cov in coverage.items():
            c=cov['counts'];T=c['total_events']; fam,scope,event,period,month=ctx
            for field in RATIOS:
                n=c[field[:-9]]; expected=None if not T or n is None else n/T
                actual=cov[field]
                self.equal('coverage ratio '+str((ctx,field)),True,
                           actual is None if expected is None else actual is not None and math.isclose(actual,expected,rel_tol=1e-12,abs_tol=1e-12))
            for prefix in ['screen_id','screen_class','screen_class_joint']+(['board','board_screen_joint','triple_joint'] if fam=='quickplay' else []):
                k,n,v=[c[prefix+'_'+s+'_events'] for s in ['key','nonnull','valid']]
                self.equal('coverage ordering '+str((ctx,prefix)),True,0<=v<=n<=k<=T)
            I,C=c['screen_id_valid_events'],c['screen_class_valid_events'];IC=c['screen_class_joint_valid_events']
            self.equal('IC subset '+str(ctx),True,IC<=min(I,C))
            self.gate('G06 class population '+str(ctx),I==C==IC,dict(I=I,C=C,IC=IC),applicable=bool(I or C))
            if fam=='quickplay':
                B,BI,BIC=[c[x] for x in ['board_valid_events','board_screen_joint_valid_events','triple_joint_valid_events']]
                self.equal('BI/triple subsets '+str(ctx),True,BI<=min(B,I) and BIC<=min(BI,IC))
                self.gate('G07 board population '+str(ctx),B==I==BI,dict(B=B,I=I,BI=BI,BIC=BIC),applicable=bool(B or I))
            self.gate('G05 joint technical coverage '+str(ctx),True,dict(total=T,I=I,C=C,IC=IC),applicable=bool(T))
            relations=['screen_class']+(['board_screen','board_screen_class'] if fam=='quickplay' else [])
            for rel in relations:
                n=3 if rel=='board_screen_class' else 2; categories=pres.get((ctx,rel),{})
                self.equal('presence complete '+str((ctx,rel)),{f'{i:0{n}b}' for i in range(2**n)},set(categories))
                self.equal('presence mass '+str((ctx,rel)),T,sum(categories.values()))
                prefix={'screen_class':'screen_class_joint','board_screen':'board_screen_joint','board_screen_class':'triple_joint'}[rel]
                self.equal('joint keys from presence '+str((ctx,rel)),c[prefix+'_key_events'],categories.get('1'*n))
                first,second=('screen_id','screen_class') if rel=='screen_class' else ('board','screen_id')
                if n==2:
                    self.equal('individual keys from presence '+str((ctx,rel)),
                               [c[first+'_key_events'],c[second+'_key_events']],
                               [sum(v for k,v in categories.items() if k[0]=='1'),sum(v for k,v in categories.items() if k[1]=='1')])
            for param,prefix in [('firebase_screen_id','screen_id'),('firebase_screen_class','screen_class')]+([('board','board')] if fam=='quickplay' else []):
                q=pq.get((ctx,param))
                self.equal('parameter row presence '+str((ctx,param)),bool(T),q is not None)
                if q is None:continue
                self.equal('parameter coverage reconciliation '+str((ctx,param)),
                           [T,c[prefix+'_key_events'],c[prefix+'_nonnull_events'],c[prefix+'_valid_events']],
                           [q['total_events'],q['source_events_with_key'],q['source_events_nonnull'],q['technically_valid_events']])
                R,K,D=q['parameter_record_count'],q['source_events_with_key'],q['source_events_with_repeated_key']
                slots=sum(q['non_null_'+s+'_count'] for s in ['string','int','float','double']);null=q['all_null_value_count'];conf=q['multiple_type_value_count']
                self.equal('parameter record bounds '+str((ctx,param)),True,
                           D<=K and R>=K+D and 0<=null<=R and R-null+conf<=slots<=4*(R-null) and conf<=R-null)
                self.gate(('G02' if param=='firebase_screen_id' else 'G01')+' storage '+str((ctx,param)),
                          q['unexpected_type_records']==0 and (q['non_null_string_count']==0 if param=='firebase_screen_id' else
                          sum(q['non_null_'+s+'_count'] for s in ['int','float','double'])==0),
                          {k:q[k] for k in ['non_null_string_count','non_null_int_count','non_null_float_count','non_null_double_count','unexpected_type_records']},applicable=bool(R))
                self.gate('G03 clean keys/slots '+str((ctx,param)),D==null==conf==0,
                          dict(duplicates=D,all_null=null,conflicts=conf),applicable=bool(R))
                self.gate('G04 all strings nonblank '+str((ctx,param)),q['empty_string_records']+q['whitespace_only_records']==0,
                          {k:q[k] for k in ['empty_string_records','whitespace_only_records','trim_would_change_records','lower_would_change_records']},applicable=bool(q['non_null_string_count']))
                if param=='firebase_screen_id':
                    for tag,slot in [('INT64','int'),('FLOAT','float'),('DOUBLE','double')]:
                        nq=num.get((ctx,tag)); expected=q['non_null_'+slot+'_count']
                        self.equal('numeric slot mass '+str((ctx,tag)),expected,nq['numeric_value_count'] if nq else 0)
                        self.equal('numeric row existence '+str((ctx,tag)),bool(expected),nq is not None)
                        if nq:
                            self.equal('numeric finite conservation '+str((ctx,tag)),expected,nq['finite_count']+nq['nan_count']+nq['infinity_count'])
                            self.equal('numeric anomaly bounds '+str((ctx,tag)),True,all(nq[k]<=expected for k in NQ[:8]))
                            self.gate('G04 clean numeric '+str((ctx,tag)),not any(nq[k] for k in ['nan_count','infinity_count','fractional_count','unsafe_float_range_count']),nq,applicable=bool(expected))
            # CSV05/13 are historical comparators: differences are preserved as technical reconciliation failures.
            if period=='all_period':
                names=[event] if scope=='event' else [e for e,f in catalog.items() if f==fam]
                self.equal('CSV05 baseline '+str(ctx),sum(baseline[e] for e in names),T,source='CSV05 vs CSV28A')
                for param in ['firebase_screen_id','firebase_screen_class']+(['board'] if fam=='quickplay' else []):
                    selected=[inventory[e,param] for e in names if (e,param) in inventory];q=pq.get((ctx,param),{})
                    for field in ['parameter_record_count','source_events_with_key','source_events_with_repeated_key','non_null_string_count','non_null_int_count','non_null_float_count','non_null_double_count','all_null_value_count','multiple_type_value_count']:
                        self.equal('CSV13 '+str((ctx,param,field)),sum(integer(x[field]) for x in selected),q.get(field),source='CSV13 vs CSV28A')
        expected_pq={(ctx,param) for ctx,cov in coverage.items() if cov['counts']['total_events']
                     for param in ['firebase_screen_id','firebase_screen_class']+(['board'] if ctx[0]=='quickplay' else [])}
        self.equal('parameter quality exact keys',expected_pq,set(pq))
        expected_num={(ctx,tag) for (ctx,param),q in pq.items() if param=='firebase_screen_id'
                      for tag,slot in [('INT64','int'),('FLOAT','float'),('DOUBLE','double')]
                      if q['non_null_'+slot+'_count']}
        self.equal('numeric quality exact keys',expected_num,set(num))
        for (ctx,tag),n in num.items():
            finite=n['finite_count']
            self.equal('numeric extrema NULL semantics '+str((ctx,tag)),finite==0,
                       n['min_finite'] is None and n['max_finite'] is None)
            if finite and n['min_finite'] is not None and n['max_finite'] is not None:
                self.equal('numeric extrema order '+str((ctx,tag)),True,n['min_finite']<=n['max_finite'])
            if tag=='INT64':
                self.equal('INT64 extrema range '+str(ctx),True,
                           n['exact_int_min'] is not None and n['exact_int_max'] is not None and
                           -(2**63)<=n['exact_int_min']<=n['exact_int_max']<=2**63-1)
        # Exact family and monthly event/parameter mass; only additive counters summed.
        for ctx,cov in coverage.items():
            fam,scope,event,period,month=ctx;c=cov['counts']
            if scope=='family':
                children=[coverage[(fam,'event',e,period,month)]['counts'] for e,f in catalog.items() if f==fam]
                for field in BASE_COUNTS:
                    if c[field] is not None:self.equal('family mass '+str((ctx,field)),sum(x[field] for x in children),c[field])
                for param in ['firebase_screen_id','firebase_screen_class']+(['board'] if fam=='quickplay' else []):
                    q=pq.get((ctx,param))
                    children_q=[pq.get(((fam,'event',e,period,month),param)) for e,f in catalog.items() if f==fam]
                    if q:
                        for field in PQ:self.equal('family parameter mass '+str((ctx,param,field)),q[field],sum(x[field] for x in children_q if x))
                for tag in ['INT64','FLOAT','DOUBLE']:
                    n=num.get((ctx,tag))
                    children_n=[num.get(((fam,'event',e,period,month),tag)) for e,f in catalog.items() if f==fam]
                    if n:
                        for field in NQ[:8]:self.equal('family numeric mass '+str((ctx,tag,field)),n[field],sum(x[field] for x in children_n if x))
            if period=='all_period':
                months=[coverage[(fam,scope,event,'month',m)]['counts'] for m in MONTHS]
                self.equal('calendar event mass '+str(ctx),c['total_events'],sum(x['total_events'] for x in months)+c['invalid_date_events'])
                self.equal('monthly invalid dates '+str(ctx),0,sum(x['invalid_date_events'] for x in months))
                for field in BASE_COUNTS:
                    if c[field] is not None and field not in ['total_events','invalid_date_events']:
                        delta=c[field]-sum(x[field] for x in months)
                        self.equal('calendar subset mass '+str((ctx,field)),True,0<=delta<=c['invalid_date_events'])
                for param in ['firebase_screen_id','firebase_screen_class']+(['board'] if fam=='quickplay' else []):
                    q=pq.get((ctx,param));mq=[pq.get(((fam,scope,event,'month',m),param)) for m in MONTHS]
                    if q and not c['invalid_date_events']:
                        for field in PQ:self.equal('monthly parameter mass '+str((ctx,param,field)),q[field],sum(x[field] for x in mq if x))
        if metadata_only:
            return self.finish(bytype,coverage)
        expected_summaries={};expected_deps={};expected_temporals={};pairsets={}
        for ctx,cov in coverage.items():
            for rep in ['raw','normalized']:
                for rel in ['screen_class']+(['board_screen'] if ctx[0]=='quickplay' else []):
                    p=pairs.get((ctx,rep,rel),{});joint=cov['counts'][('board_screen' if rel=='board_screen' else 'screen_class')+'_joint_valid_events']
                    self.equal('relation joint mass '+str((ctx,rep,rel)),joint,sum(d['event_count'] for d in p.values()))
                    left=defaultdict(set);right=defaultdict(set)
                    for (l,r),d in p.items():left[l].add(r);right[r].add(l)
                    for (l,r),d in p.items():
                        self.equal('pair degrees '+str((ctx,rep,rel,l,r)),[len(left[l]),len(right[r])],[d['rights_per_left'],d['lefts_per_right']])
                        self.equal('pair count/date bounds '+str((ctx,rep,rel,l,r)),True,d['event_count']>0 and d['reported_dates']<=d['event_count'])
                    if p:
                        summary=dict(joint_valid_events=joint,distinct_pairs=len(p),distinct_left=len(left),distinct_right=len(right),
                                     ambiguous_left=sum(len(s)>1 for s in left.values()),ambiguous_right=sum(len(s)>1 for s in right.values()),
                                     events_affected_left=sum(d['event_count'] for (l,r),d in p.items() if len(left[l])>1),
                                     events_affected_right=sum(d['event_count'] for (l,r),d in p.items() if len(right[r])>1),
                                     events_affected_either=sum(d['event_count'] for (l,r),d in p.items() if len(left[l])>1 or len(right[r])>1))
                        expected_summaries[ctx,rep,rel]=summary
                    for direction,sets,idx in [('left_to_right',left,0),('right_to_left',right,1)]:
                        for det,counterparts in sets.items():
                            expected_deps[ctx,rep,rel,direction,det]=dict(counterpart_count=len(counterparts),event_count=sum(d['event_count'] for keys,d in p.items() if keys[idx]==det))
                            pairsets[ctx,rep,rel,direction,det]=counterparts
                    direction='right_to_left' if rel=='board_screen' else 'left_to_right';sets=right if rel=='board_screen' else left
                    self.gate(('G08' if rel=='board_screen' else 'G09')+' FD '+str((ctx,rep)),all(len(s)==1 for s in sets.values()),
                              dict(determinants=len(sets),ambiguous=sum(len(s)>1 for s in sets.values()),joint=joint),applicable=bool(joint))
                # raw to normalized bridge, oriented screen->peer; preserve all weights.
            for rel in ['screen_class']+(['board_screen'] if ctx[0]=='quickplay' else []):
                derived=Counter(); actual=Counter();parse_ok=True
                try:
                    for (l,r),d in pairs.get((ctx,'raw',rel),{}).items():
                        screen,peer=(r,l) if rel=='board_screen' else (l,r)
                        derived[normalize_raw_screen(screen),peer]+=d['event_count']
                    for (l,r),d in pairs.get((ctx,'normalized',rel),{}).items():
                        screen,peer=(r,l) if rel=='board_screen' else (l,r)
                        if str(integer(screen))!=screen: raise ValueError('Noncanonical normalized ID')
                        actual[screen,peer]+=d['event_count']
                except ValueError as exc:
                    parse_ok=False;self.equal('raw ID technical parse '+str((ctx,rel)),'valid',str(exc))
                self.equal('G11 bridge technical '+str((ctx,rel)),dict(derived),dict(actual))
                self.gate('G11/G12 bridge '+str((ctx,rel)),parse_ok and derived==actual,dict(raw_collapsed=dict(derived),normalized=dict(actual)),applicable=bool(derived or actual))
        self.equal('relation summary keys',set(expected_summaries),set(summaries))
        for key,expected in expected_summaries.items():self.equal('relation summary '+str(key),expected,{k:summaries.get(key,{}).get(k) for k in SUMMARY})
        self.equal('global dependency keys',set(expected_deps),set(deps))
        for key,expected in expected_deps.items():self.equal('global dependency '+str(key),expected,deps.get(key))
        histories=defaultdict(list)
        for key,sets in pairsets.items():
            ctx,rep,rel,direction,det=key
            if ctx[3]=='month':histories[ctx[:3],rep,rel,direction,det].append((ctx[4],sets,key))
        for h,months in histories.items():
            previous=None
            for month,values,key in sorted(months):
                expected=dict(expected_deps[key],previous_observed_month=previous[0] if previous else None,
                              added_counterparts=len(values-previous[1]) if previous else None,
                              removed_counterparts=len(previous[1]-values) if previous else None,
                              observed_set_changed=values!=previous[1] if previous else None,
                              unobserved_month_gap=((date.fromisoformat(month).year-date.fromisoformat(previous[0]).year)*12+
                                                    date.fromisoformat(month).month-date.fromisoformat(previous[0]).month>1) if previous else None)
                expected_temporals[key]=expected;previous=(month,values)
        self.equal('temporal keys',set(expected_temporals),set(temporals))
        for key,expected in expected_temporals.items():self.equal('G13 temporal exact sets '+str(key),expected,temporals.get(key))
        # Family pair/event mass, all-period versus calendar pair union (not sum of distinct counts).
        for (ctx,rep,rel),p in pairs.items():
            fam,scope,event,period,month=ctx
            if scope=='family':
                combined=Counter()
                for e,f in catalog.items():
                    if f==fam:
                        for pair,d in pairs.get(((fam,'event',e,period,month),rep,rel),{}).items():combined[pair]+=d['event_count']
                self.equal('pooled pair mass '+str((ctx,rep,rel)),dict(combined),{k:d['event_count'] for k,d in p.items()})
            if period=='all_period' and not coverage[ctx]['counts']['invalid_date_events']:
                combined=Counter()
                for m in MONTHS:
                    for pair,d in pairs.get(((fam,scope,event,'month',m),rep,rel),{}).items():combined[pair]+=d['event_count']
                self.equal('monthly pair mass '+str((ctx,rep,rel)),dict(combined),{k:d['event_count'] for k,d in p.items()})
                # Reported DATE sets are disjoint across calendar months, unlike user/ID sets.
                dates=Counter()
                for m in MONTHS:
                    for pair,d in pairs.get(((fam,scope,event,'month',m),rep,rel),{}).items():dates[pair]+=d['reported_dates']
                self.equal('monthly reported-date mass '+str((ctx,rep,rel)),dict(dates),{k:d['reported_dates'] for k,d in p.items()})
        # Explicit registry entries for gate IDs that are composite/require future evidence.
        self.gate('G00 reconciliation',not any(x['status']=='FAIL' for x in self.checks if x['kind']=='technical'),
                  dict(selected=sum(coverage[(f,'event',e,'all_period',None)]['counts']['total_events'] for e,f in catalog.items())))
        self.gate('G10 pair/dependency conservation',not any(x['status']=='FAIL' and ('relation' in x['name'] or 'dependency' in x['name']) for x in self.checks if x['kind']=='technical'),dict(pair_rows=len(bytype['relation_pair'])))
        self.gate('G13 temporal reconstruction',not any(x['status']=='FAIL' and 'temporal' in x['name'] for x in self.checks if x['kind']=='technical'),dict(rows=len(temporals)))
        self.unknown('G14 future JOIN/consumer verification','A supplies pair keys; future D JOIN and user payloads not executed')
        self.unknown('G15 common-source transfer','Unpinned wildcard read; no immutable common snapshot proved')
        return self.finish(bytype,coverage)

    def finish(self, bytype, coverage):
        result=dict(checks=self.checks,status_counts={kind:dict(Counter(x['status'] for x in self.checks if x['kind']==kind)) for kind in ['technical','empirical']},
                    row_counts={k:len(v) for k,v in bytype.items()},coverage=[dict(context=k,counts=v['counts']) for k,v in coverage.items()])
        result['technical_pass']=not any(x['status']=='FAIL' for x in self.checks if x['kind']=='technical')
        return result


DEFAULT_BASELINE = Path('data/processed/phase2/05_event_inventory.csv')
DEFAULT_INVENTORY = Path('data/processed/phase2/13_event_parameter_coverage.csv')


def evidence_checksum(path):
    with Path(path).open('rb') as handle:
        return hashlib.file_digest(handle, 'sha256').hexdigest()


def validation_inputs(path, baseline_path, inventory_path):
    """Read explicit evidence files and hash their actual bytes; missing files fail.

    Synthetic callers supply generated CSV paths, never fabricated provenance.
    Production defaults still require the complete private evidence bundle.
    """
    paths = [Path(p) for p in (path, baseline_path, inventory_path)]
    hashes = {str(p): evidence_checksum(p) for p in paths}
    with paths[1].open(newline='') as h:
        reader = csv.DictReader(h)
        if not {'event_name', 'event_count'} <= set(reader.fieldnames or []):
            raise ValueError('Baseline CSV schema')
        baseline = {r['event_name']: int(r['event_count']) for r in reader}
    with paths[2].open(newline='') as h:
        reader = csv.DictReader(h)
        if not {'row_type', 'event_name', 'parameter_key'} <= set(reader.fieldnames or []):
            raise ValueError('Inventory CSV schema')
        inventory = {(r['event_name'], r['parameter_key']): r for r in reader
                     if r['row_type'] == 'parameter'}
    return baseline, inventory, hashes


def verify_provenance(hashes):
    for path, expected in hashes.items():
        if evidence_checksum(path) != expected:
            raise AssertionError('Evidence mutated during validation: ' + path)


def validate_file(path, registry, *, catalog=None, baseline_path=DEFAULT_BASELINE,
                  inventory_path=DEFAULT_INVENTORY):
    csv.field_size_limit(10_000_000)
    checksum=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
    before=checksum(path)
    with Path(path).open(newline='',encoding='utf-8') as handle:
        reader=csv.DictReader(handle)
        if reader.fieldnames != COLUMNS:raise ValueError('CSV column order/schema mismatch')
        rows=list(reader)
    baseline, inventory, provenance = validation_inputs(path, baseline_path, inventory_path)
    result=Validator().validate(rows,catalog if catalog is not None else catalog_from_sql(),baseline,inventory)
    verify_provenance(provenance)
    result.update(checksum_before=before,checksum_after=checksum(path),source_sha256=provenance)
    if result['checksum_before']!=result['checksum_after']:raise AssertionError('Input mutated')
    # Sets in schema-key checks are made deterministic structured lists; compound dictionary keys use codec.
    def serializable(x):
        if isinstance(x,set):return sorted(x,key=repr)
        if isinstance(x,dict):return {k:serializable(v) for k,v in x.items()}
        if isinstance(x,list):return [serializable(v) for v in x]
        if isinstance(x,tuple):return tuple(serializable(v) for v in x)
        return x
    result=serializable(result)
    encoded=encode_evidence(result)
    with gzip.open(registry,'wt',encoding='utf-8') as h:json.dump(encoded,h,ensure_ascii=False,allow_nan=False)
    with gzip.open(registry,'rt',encoding='utf-8') as h:restored=decode_evidence(json.load(h))
    if restored!=result:raise AssertionError('Registry roundtrip loss')
    return result


if __name__=='__main__':
    result=validate_file('data/processed/phase2/28a_board_screen_identity.csv','notes/phase2_board_screen_identity_validation_registry.json.gz')
    print(json.dumps({k:result[k] for k in ['technical_pass','status_counts','row_counts','checksum_before','checksum_after']},indent=2))
