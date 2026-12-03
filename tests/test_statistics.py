import numpy as np
import pytest
from src.estimators import srm, benjamini_hochberg, bootstrap_mean_difference, permutation_mean_test
from src.experiment_design import sample_size_proportions

def test_srm_reference():
    assert srm(44700,45489) == pytest.approx(0.0086, abs=0.0001)
    assert srm(100,100) == 1

def test_fdr_unsorted_and_monotone():
    assert benjamini_hochberg([0.04,0.001,0.03]).tolist() == pytest.approx([0.04,0.003,0.04])

def test_bootstrap_constant_difference_and_sign():
    assert bootstrap_mean_difference(np.zeros(20),np.ones(20)) == (1,1)
    assert permutation_mean_test(np.zeros(20),np.ones(20),999) <= 0.01

def test_planning_reference_and_scaling():
    assert sample_size_proportions(0.2,0.01) == 25583
    assert sample_size_proportions(0.2,0.005) > sample_size_proportions(0.2,0.01)
    with pytest.raises(ValueError): sample_size_proportions(0.99,0.1)

def test_design_independent_power_equation():
    # Независимая проверка двусторонней мощности через распределение статистики.
    from scipy.stats import norm
    def planned_power(n):
        critical = norm.isf(.025)*(2*.205*.795/n)**.5
        se = ((.2*.8+.21*.79)/n)**.5
        return norm.sf((critical-.01)/se)+norm.cdf((-critical-.01)/se)
    n = sample_size_proportions(.2,.01)
    assert planned_power(n) >= .80
    assert planned_power(n-1) < .80


def test_bh_independent_scipy_check():
    from scipy.stats import false_discovery_control
    p = np.random.default_rng(12).uniform(size=20)
    np.testing.assert_allclose(benjamini_hochberg(p),false_discovery_control(p,method='bh'))


def test_compressed_permutation_against_exact_enumeration():
    from itertools import combinations
    a,b=np.array([0.,1.,3.]),np.array([2.,4.,8.])
    pooled=np.r_[a,b]
    observed=abs(b.mean()-a.mean())
    extreme=0
    choices=list(combinations(range(6),3))
    for choice in choices:
        total=pooled[list(choice)].sum()
        extreme += abs(total/3-(pooled.sum()-total)/3) >= observed-1e-12
    expected=extreme/len(choices)
    assert permutation_mean_test(a,b,n_resamples=20000) == pytest.approx(expected,abs=.015)


def test_bca_against_independent_scipy_bootstrap():
    from scipy.stats import bootstrap
    a=np.array([0.,1.,2.,3.,9.]); b=np.array([0.,2.,3.,6.,7.,12.])
    result=bootstrap((a,b),lambda x,y,axis: y.mean(axis=axis)-x.mean(axis=axis),
                     n_resamples=40000,method='BCa',rng=np.random.default_rng(2))
    actual=bootstrap_mean_difference(a,b,n_resamples=40000,seed=2,method='BCa')
    np.testing.assert_allclose(actual,result.confidence_interval,atol=.2,rtol=0)


def test_saved_raw_ci_is_shared_with_sensitivity():
    from pathlib import Path
    import pandas as pd
    root=Path(__file__).resolve().parents[1]
    effects=pd.read_csv(root/'reports/phase1_effects.csv').set_index('metric')
    sensitivity=pd.read_csv(root/'reports/phase1_rounds_sensitivity.csv').set_index('scenario')
    np.testing.assert_array_equal(effects.loc['sum_gamerounds',['ci_low','ci_high']].to_numpy(),
                                  sensitivity.loc['all_players',['ci_low','ci_high']].to_numpy())
