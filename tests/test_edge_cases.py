"""Граничные входы и независимые проверки статистических веток."""

from pathlib import Path

import duckdb
import numpy as np
import pandas as pd
import pytest
from scipy.stats import chi2_contingency, hypergeom

from src.estimators import (
    bca_acceleration,
    benjamini_hochberg,
    bootstrap_mean_difference,
    permutation_mean_test,
    proportion_test,
    srm,
    srm_test,
)
from src.presentation import russian_table


def test_proportion_against_pearson_and_series_indexes():
    control = pd.Series([1] * 8 + [0] * 12, index=range(20))
    treatment = pd.Series([1] * 16 + [0] * 14, index=range(100, 130))
    _, expected, _, _ = chi2_contingency([[8, 12], [16, 14]], correction=False)
    assert proportion_test(control, treatment) == pytest.approx(expected)
    assert proportion_test(control.to_numpy(), treatment.to_numpy()) == pytest.approx(expected)


@pytest.mark.parametrize('outcome', [0, 1])
def test_proportion_constant_outcomes(outcome):
    with np.errstate(all='raise'):
        assert proportion_test([outcome] * 3, [outcome] * 7) == 1.0


@pytest.mark.parametrize('invalid', [[], [np.nan], [np.inf], [[0, 1]], ['text']])
def test_invalid_samples_raise(invalid):
    for function in (proportion_test, bootstrap_mean_difference, permutation_mean_test):
        with pytest.raises(ValueError):
            function(invalid, [0, 1])
        with pytest.raises(ValueError):
            function([0, 1], invalid)


def test_proportion_rejects_nonbinary_values():
    with pytest.raises(ValueError, match='бинарные'):
        proportion_test([0, .5], [0, 1])


@pytest.mark.parametrize('count', [0, -1, 1.5, True])
def test_invalid_resample_count(count):
    for function in (bootstrap_mean_difference, permutation_mean_test):
        with pytest.raises(ValueError, match='n_resamples'):
            function([0, 1], [1, 2], n_resamples=count)


def test_bca_degenerate_and_too_short():
    for control, treatment in [([0, 0], [1, 1]), ([1], [0, 1])]:
        with pytest.raises(ValueError):
            bca_acceleration(control, treatment)
        with pytest.raises(ValueError):
            bootstrap_mean_difference(control, treatment, method='BCa')
    with pytest.raises(ValueError, match='Метод'):
        bootstrap_mean_difference([0, 1], [1, 2], method='unknown')


def test_bootstrap_boolean_series_with_different_indexes():
    control = pd.Series([False, True, False], index=[2, 4, 6])
    treatment = pd.Series([True, True, False], index=[11, 12, 13])
    expected = bootstrap_mean_difference(control.to_numpy(), treatment.to_numpy())
    assert bootstrap_mean_difference(control, treatment) == expected


def test_bh_boundary_values():
    np.testing.assert_array_equal(benjamini_hochberg([1, 0, 1, 0]), [1, 0, 1, 0])


@pytest.mark.parametrize('invalid', [[], [np.nan], [-.1], [1.1], [[.1, .2]]])
def test_bh_invalid_values(invalid):
    with pytest.raises(ValueError):
        benjamini_hochberg(invalid)


def test_binary_permutation_against_hypergeometric_tail():
    control = np.array([1, 0, 0, 0])
    treatment = np.array([1, 1, 1, 0, 0])
    support = np.arange(5)
    differences = support / 5 - (4 - support) / 4
    observed = treatment.mean() - control.mean()
    expected = hypergeom.pmf(support, 9, 4, 5)[
        np.abs(differences) >= abs(observed) - 1e-12
    ].sum()
    actual = permutation_mean_test(control, treatment, n_resamples=30_000)
    assert actual == pytest.approx(expected, abs=.012)


def test_arbitrary_values_with_partial_final_batch():
    # 513 итераций: два полных пакета по 256 и последний пакет из одной выборки.
    from itertools import combinations
    a, b = np.array([.1, .7, 2.3]), np.array([.3, 1.9, 6.2])
    pooled = np.r_[a, b]
    observed = abs(b.mean() - a.mean())
    effects = []
    for subset in combinations(range(6), 3):
        group_sum = pooled[list(subset)].sum()
        effects.append(group_sum / 3 - (pooled.sum() - group_sum) / 3)
    expected = np.mean(np.abs(effects) >= observed - 1e-12)
    assert permutation_mean_test(a, b, n_resamples=513) == pytest.approx(expected, abs=.05)


def test_srm_exposes_same_statistic_and_pvalue():
    result = srm_test(44_700, 45_489)
    assert result.statistic == pytest.approx((44_700 - 45_489) ** 2 / 90_189)
    assert result.pvalue == srm(44_700, 45_489)
    with pytest.raises(ValueError):
        srm_test(np.nan, 10)


@pytest.mark.parametrize('dtype', ['object', 'string', 'category'])
def test_russian_table_text_types_and_missing(dtype):
    frame = pd.DataFrame({'version': pd.Series(['gate_30', 'gate_40', None], dtype=dtype)})
    original = frame.copy(deep=True)
    result = russian_table(frame)
    assert result['Группа'].iloc[:2].tolist() == ['Барьер 30', 'Барьер 40']
    assert pd.isna(result['Группа'].iloc[2])
    pd.testing.assert_frame_equal(frame, original)


def test_russian_table_preserves_boolean_and_numeric_values():
    frame = pd.DataFrame({'flag': pd.Series([True, None], dtype='boolean'), 'n': [2, 3]})
    result = russian_table(frame)
    pd.testing.assert_series_equal(result.flag, frame.flag)
    np.testing.assert_array_equal(result['Игроков'], [2, 3])


def test_sql_comments_and_semicolons_inside_strings():
    root = Path(__file__).resolve().parents[1]
    sql = (root / 'sql/cookie_cats_quality_checks.sql').read_text(encoding='utf-8')
    players = pd.DataFrame({
        'userid': [1, 2], 'version': ['gate_30', 'gate_40'],
        'sum_gamerounds': [0, 1], 'retention_1': [False, True], 'retention_7': [False, False],
    })
    with duckdb.connect() as connection:
        connection.register('cookie_cats', players)
        statements = connection.extract_statements(sql + '\n-- конец; ещё комментарий\n')
        assert len(statements) == 2
        audit, groups = [connection.execute(statement.query).df() for statement in statements]
        assert audit.loc[0, 'rows'] == 2
        assert groups.players.sum() == 2
        quoted = connection.extract_statements("SELECT ';' AS text; -- конец\n")
        assert len(quoted) == 1
        assert connection.execute(quoted[0].query).fetchone() == (';',)
