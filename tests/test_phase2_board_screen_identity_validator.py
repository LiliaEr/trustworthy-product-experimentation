"""Full synthetic CSV28A contracts and corruptions; offline only."""
import json
from copy import deepcopy
from collections import Counter, defaultdict
import unittest
from scripts.validate_phase2_board_screen_identity import Validator, CONTEXT, MONTHS, BASE_COUNTS, RATIOS, PQ, NQ
from scripts.merge_phase2_board_screen_modules import COLUMNS
from scripts.validate_phase2_board_screen_gates import normalize_raw_screen


def fixture():
    catalog={'level_start_quickplay':'quickplay'};name=next(iter(catalog));rows=[]
    raw=json.dumps(dict(storage_type='INT64',int_value=7,float_value=None,double_value=None))
    inventory={}
    def emit(kind,ctx,metrics,entity='not_applicable',rep='not_applicable',direction=None,key=None,peer=None):
        r=dict(zip(COLUMNS,[kind,*ctx,rep,entity,direction,key,peer,None,json.dumps(metrics)]))
        rows.append(r)
    def embedded(ctx,**values):return dict(zip(CONTEXT,ctx),**values)
    for scope,event in [('event',name),('family','__QUICKPLAY__')]:
        for period,month in [('all_period',None)]+[('month',m) for m in MONTHS]:
            ctx=('quickplay',scope,event,period,month);T=2 if month in [None,MONTHS[0]] else 0
            counts=embedded(ctx,**{k:T for k in BASE_COUNTS});counts['invalid_date_events']=0
            emit('coverage',ctx,dict(counts=counts,**{k:(1.0 if T else None) for k in RATIOS}))
            for relation,n in [('screen_class',2),('board_screen',2),('board_screen_class',3)]:
                for i in range(2**n):emit('presence',ctx,dict(event_count=T if i==2**n-1 else 0),relation,direction=f'{i:0{n}b}')
            if not T:continue
            for param in ['board','firebase_screen_id','firebase_screen_class']:
                q=embedded(ctx,parameter_key=param,**{k:0 for k in PQ})
                for field in ['total_events','parameter_record_count','source_events_with_key','source_events_nonnull','technically_valid_events']:
                    q[field]=T
                q['non_null_int_count' if param=='firebase_screen_id' else 'non_null_string_count']=T
                emit('parameter_quality',ctx,q,param)
                if scope=='event' and period=='all_period':inventory[name,param]={k:str(v) for k,v in q.items()}
            nq=embedded(ctx,storage_type='INT64',**{k:0 for k in NQ})
            nq.update(numeric_value_count=T,finite_count=T,min_finite=7.0,max_finite=7.0,exact_int_min=7,exact_int_max=7)
            emit('numeric_quality',ctx,nq,'screen_id',direction='INT64')
            for rep,screen in [('raw',raw),('normalized','7')]:
                for relation,left,right in [('board_screen','Board',screen),('screen_class',screen,'Game')]:
                    emit('relation_pair',ctx,dict(event_count=T,reported_dates=1,rights_per_left=1,lefts_per_right=1),relation,rep,key=left,peer=right)
                    summary=embedded(ctx,representation=rep,relation=relation,joint_valid_events=T,distinct_pairs=1,distinct_left=1,distinct_right=1,
                                     ambiguous_left=0,ambiguous_right=0,events_affected_left=0,events_affected_right=0,events_affected_either=0)
                    emit('relation_summary',ctx,summary,relation,rep)
                    for direction,det in [('left_to_right',left),('right_to_left',right)]:
                        emit('global_dependency',ctx,dict(counterpart_count=1,event_count=T),relation,rep,direction,det)
                        if period=='month':emit('global_temporal',ctx,dict(counterpart_count=1,event_count=T,previous_observed_month=None,
                                                added_counterparts=None,removed_counterparts=None,observed_set_changed=None,unobserved_month_gap=None),relation,rep,direction,det)
    return rows,catalog,{name:2},inventory


def fixture_files(root, rows=None):
    """Write generated evidence outside the repo; all provenance is real bytes."""
    import csv
    from pathlib import Path
    root = Path(root)
    original, catalog, baseline, inventory = fixture()
    path, baseline_path, inventory_path = [root / n for n in
        ('synthetic.csv', 'synthetic_baseline.csv', 'synthetic_inventory.csv')]
    with path.open('w', newline='') as h:
        writer = csv.DictWriter(h, fieldnames=COLUMNS)
        writer.writeheader(); writer.writerows(original if rows is None else rows)
    with baseline_path.open('w', newline='') as h:
        writer = csv.DictWriter(h, fieldnames=['event_name', 'event_count'])
        writer.writeheader()
        writer.writerows(dict(event_name=k, event_count=v) for k, v in baseline.items())
    records = [dict(value, row_type='parameter') for value in inventory.values()]
    with inventory_path.open('w', newline='') as h:
        writer = csv.DictWriter(h, fieldnames=list(records[0]))
        writer.writeheader(); writer.writerows(records)
    return path, catalog, baseline_path, inventory_path


def assert_provenance(test, result, paths):
    import hashlib
    test.assertEqual(result['source_sha256'], {
        str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})


def run(rows=None):
    rs,c,b,i=fixture()
    return Validator().validate(rs if rows is None else rows,c,b,i)


class CSVValidatorTests(unittest.TestCase):
    def test_bigquery_reported_month_is_date(self):
        from scripts.validate_phase2_board_screen_identity import BQ_TYPES
        self.assertEqual(len(BQ_TYPES),len(COLUMNS))
        self.assertEqual(BQ_TYPES[COLUMNS.index('reported_month')],'DATE')
        self.assertEqual(BQ_TYPES[COLUMNS.index('bucket')],'INTEGER')

    def test_complete_fixture(self):
        result=run()
        fails=[x for x in result['checks'] if x['kind']=='technical' and x['status']=='FAIL']
        self.assertEqual(fails,[])
        self.assertTrue(result['technical_pass'])
        for gate in range(16):
            self.assertTrue(any(f'G{gate:02}' in x['name'] for x in result['checks']),gate)

    def test_duplicate_and_privacy_and_extra_metrics_rejected(self):
        original=fixture()[0]
        variants=[]
        rows=deepcopy(original);rows.append(deepcopy(rows[0]));variants.append(rows)
        for field in ['user_key','distinct_users','unidentified_events']:
            rows=deepcopy(original);data=json.loads(rows[0]['metrics_json']);data[field]=0;rows[0]['metrics_json']=json.dumps(data);variants.append(rows)
        for rows in variants:
            with self.subTest(n=len(rows)):self.assertFalse(run(rows)['technical_pass'])

    def test_missing_coverage_context_fails(self):
        rows=fixture()[0];rows=[r for r in rows if not(r['row_type']=='coverage' and r['reported_month']==MONTHS[4])]
        self.assertFalse(run(rows)['technical_pass'])

    def test_bool_count_and_wrong_null_semantics_fail(self):
        for modify in ['count','month','bucket','unknown_type']:
            rows=fixture()[0]
            if modify=='count':
                d=json.loads(rows[0]['metrics_json']);d['counts']['total_events']=True;rows[0]['metrics_json']=json.dumps(d)
            if modify=='month':rows[0]['reported_month']='NULL'
            if modify=='bucket':rows[0]['bucket']='0'
            if modify=='unknown_type':rows[0]['row_type']='user_dependency_hist'
            self.assertFalse(run(rows)['technical_pass'])

    def test_pair_mass_and_degree_and_bridge_corruption_fail(self):
        for field in ['event_count','rights_per_left','entity_key']:
            rows=fixture()[0];r=next(r for r in rows if r['row_type']=='relation_pair' and r['representation']=='normalized' and r['entity_kind']=='screen_class')
            if field=='entity_key':r[field]='8'
            else:
                d=json.loads(r['metrics_json']);d[field]+=1;r['metrics_json']=json.dumps(d)
            self.assertFalse(run(rows)['technical_pass'])

    def test_temporal_first_observation_nulls_not_zero(self):
        rows=fixture()[0];r=next(r for r in rows if r['row_type']=='global_temporal')
        d=json.loads(r['metrics_json']);d['added_counterparts']=0;r['metrics_json']=json.dumps(d)
        self.assertFalse(run(rows)['technical_pass'])

    def test_missingness_invariant_failure_does_not_change_technical_status(self):
        rows,c,b,i=fixture()
        # Evaluate an empirical gate independently: a technically correct result
        # may contain missing counterparts. No fake zero or assertion weakening.
        v=Validator();v.gate('G06',False,dict(I=2,C=1,IC=1))
        result=v.finish(defaultdict(dict),{})
        self.assertTrue(result['technical_pass'])
        self.assertEqual(result['status_counts']['empirical'],{'FAIL':1})

    def test_csv_registry_lossless_roundtrip_and_checksum(self):
        import csv, gzip, tempfile
        from pathlib import Path
        from unittest.mock import patch
        from scripts.validate_phase2_board_screen_identity import validate_file
        from scripts.validate_phase2_level_identity import decode_evidence
        rows,c,b,i=fixture()
        with tempfile.TemporaryDirectory() as d:
            path,c,baseline_path,inventory_path=fixture_files(d)
            registry=Path(d)/'registry.json.gz'
            result=validate_file(path,registry,catalog=c,baseline_path=baseline_path,
                                 inventory_path=inventory_path)
            assert_provenance(self,result,[path,baseline_path,inventory_path])
            self.assertTrue(result['technical_pass'])
            self.assertEqual(result['checksum_before'],result['checksum_after'])
            with gzip.open(registry,'rt') as h:restored=decode_evidence(json.load(h))
            self.assertEqual(result,restored)
            self.assertTrue(all(set(['expected','actual','status','source']) <= set(x) for x in restored['checks']))

    def test_missing_provenance_fails_closed(self):
        import tempfile
        from pathlib import Path
        from scripts.validate_phase2_board_screen_identity import validate_file
        with tempfile.TemporaryDirectory() as d:
            path,c,b,i=fixture_files(d)
            with self.assertRaises(FileNotFoundError):
                validate_file(path,Path(d)/'registry.gz',catalog=c,
                              baseline_path=Path(d)/'missing.csv',inventory_path=i)
            self.assertFalse((Path(d)/'registry.gz').exists())

    def test_provenance_mutation_rejected(self):
        import tempfile
        from scripts.validate_phase2_board_screen_identity import validation_inputs, verify_provenance
        with tempfile.TemporaryDirectory() as d:
            path,c,b,i=fixture_files(d)
            _,_,hashes=validation_inputs(path,b,i)
            b.write_text(b.read_text()+'\n')
            with self.assertRaisesRegex(AssertionError,'Evidence mutated'):
                verify_provenance(hashes)

    def test_inventory_mismatch_is_retained(self):
        rows,c,b,i=fixture();i[next(iter(c)),'board']['parameter_record_count']='1'
        result=Validator().validate(rows,c,b,i)
        self.assertFalse(result['technical_pass'])
        self.assertTrue(any(x['source']=='CSV13 vs CSV28A' and x['status']=='FAIL' for x in result['checks']))


if __name__=='__main__':unittest.main()
