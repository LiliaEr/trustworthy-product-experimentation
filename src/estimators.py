"""Оценки для двух независимых групп. Разность: эксперимент минус контроль."""

from typing import NamedTuple

import numpy as np
from scipy.stats import chi2, norm


class SRMResult(NamedTuple):
    statistic: float
    pvalue: float


def srm_test(control_n, treatment_n, treatment_share=0.5):
    """Статистика Пирсона и p-значение для заданной пропорции назначения."""
    observed = np.asarray([control_n, treatment_n], dtype=float)
    if (
        np.any(~np.isfinite(observed))
        or np.any(observed < 0)
        or np.any(observed != np.floor(observed))
        or observed.sum() == 0
        or not 0 < treatment_share < 1
    ):
        raise ValueError("Некорректные размеры групп или доля распределения")
    expected = observed.sum() * np.array([1 - treatment_share, treatment_share])
    statistic = float(np.sum((observed - expected) ** 2 / expected))
    return SRMResult(statistic, float(chi2.sf(statistic, df=1)))


def srm(control_n, treatment_n, treatment_share=0.5):
    """Только p-значение SRM; совместимость с прежними вызовами."""
    return srm_test(control_n, treatment_n, treatment_share).pvalue


def _sample(values, name, min_size=1):
    """Привести вход к одномерному конечному массиву без индекса pandas."""
    try:
        sample = np.asarray(values, dtype=float)
    except (TypeError, ValueError) as error:
        raise ValueError(f"{name}: ожидается числовая выборка") from error
    if sample.ndim != 1 or sample.size < min_size or not np.isfinite(sample).all():
        raise ValueError(f"{name}: нужна одномерная выборка без NaN/inf, минимум {min_size} значений")
    return sample


def _check_resamples(n_resamples):
    if isinstance(n_resamples, (bool, np.bool_)) or not isinstance(n_resamples, (int, np.integer)) or n_resamples <= 0:
        raise ValueError("n_resamples должен быть положительным целым числом")


def benjamini_hochberg(pvalues):
    """Скорректировать p-значения методом BH и вернуть их в исходном порядке."""
    p = np.asarray(pvalues, dtype=float)
    if (
        p.ndim != 1
        or not len(p)
        or np.any(~np.isfinite(p))
        or np.any((p < 0) | (p > 1))
    ):
        raise ValueError("Ожидаются конечные p-значения в диапазоне [0, 1]")
    order = np.argsort(p)
    adjusted = p[order] * len(p) / np.arange(1, len(p) + 1)
    adjusted = np.minimum.accumulate(adjusted[::-1])[::-1]
    result = np.empty_like(p)
    result[order] = np.minimum(adjusted, 1)
    return result


def bootstrap_mean_difference(
    control, treatment, n_resamples=20_000, seed=42, method="percentile"
):
    """95%-й интервал разности средних: процентильный или BCa.

    Ресэмплируем частоты уникальных исходов: это тот же эмпирический бутстрэп,
    что и выборка игроков с возвращением. Вычислительная экономия полезна здесь,
    поскольку значения раундов многократно повторяются.
    """
    if method not in {"percentile", "BCa"}:
        raise ValueError("Метод должен быть percentile или BCa")
    _check_resamples(n_resamples)
    min_size = 2 if method == "BCa" else 1
    control = _sample(control, "control", min_size)
    treatment = _sample(treatment, "treatment", min_size)
    rng = np.random.default_rng(seed)
    means = []
    for sample in (control, treatment):
        values, counts = np.unique(np.asarray(sample, dtype=float), return_counts=True)
        draws = rng.multinomial(len(sample), counts / counts.sum(), size=n_resamples)
        means.append(draws @ values / len(sample))
    distribution = means[1] - means[0]

    if method == "percentile":
        quantiles = [0.025, 0.975]
    elif method == "BCa":
        observed = np.mean(treatment) - np.mean(control)
        probability = (
            np.count_nonzero(distribution < observed)
            + 0.5 * np.count_nonzero(distribution == observed)
        ) / n_resamples
        if not 0 < probability < 1:
            raise ValueError("Вырожденное бутстрэп-распределение для BCa")
        z0 = norm.ppf(probability)
        acceleration = bca_acceleration(control, treatment)
        z = norm.ppf([0.025, 0.975])
        quantiles = norm.cdf(z0 + (z0 + z) / (1 - acceleration * (z0 + z)))
    else:
        raise ValueError("Метод должен быть percentile или BCa")

    return tuple(float(value) for value in np.quantile(distribution, quantiles))


def bca_acceleration(control, treatment):
    """Ускорение BCa для разности средних, без полного пересчёта jackknife."""
    a = _sample(control, "control", min_size=2)
    b = _sample(treatment, "treatment", min_size=2)
    influences = np.concatenate([-(a - a.mean()) / len(a), (b - b.mean()) / len(b)])
    denominator = 6 * np.sum(influences**2) ** 1.5
    if denominator == 0:
        raise ValueError("Нулевая дисперсия: ускорение BCa не определено")
    return float(np.sum(influences**3) / denominator)


def permutation_mean_test(control, treatment, n_resamples=100_000, seed=42):
    """Двусторонний тест разности средних при фиксированных размерах групп.

    Перераспределение частот эквивалентно перестановке игроков. Предполагается
    обменность назначения при H0; сама функция это условие не проверяет.
    """
    _check_resamples(n_resamples)
    control = _sample(control, "control")
    treatment = _sample(treatment, "treatment")
    rng = np.random.default_rng(seed)
    pooled = np.concatenate([control, treatment])
    observed = treatment.mean() - control.mean()

    if np.all((pooled == 0) | (pooled == 1)):
        successes = int(pooled.sum())
        success_t = rng.hypergeometric(
            successes, len(pooled) - successes, len(treatment), size=n_resamples
        )
        differences = (
            success_t / len(treatment) - (successes - success_t) / len(control)
        )
        extreme = np.count_nonzero(np.abs(differences) >= abs(observed) - 1e-12)
    else:
        values, counts = np.unique(pooled, return_counts=True)
        total = pooled.sum()
        extreme = 0
        batch_size = 256
        for offset in range(0, n_resamples, batch_size):
            # Не храним все перераспределения одновременно.
            draws = rng.multivariate_hypergeometric(
                counts,
                len(treatment),
                size=min(batch_size, n_resamples - offset),
                method="marginals",
            )
            sums = draws @ values
            differences = sums / len(treatment) - (total - sums) / len(control)
            extreme += np.count_nonzero(np.abs(differences) >= abs(observed) - 1e-12)
    return (extreme + 1) / (n_resamples + 1)


def proportion_test(control, treatment):
    """Двусторонний z-тест равенства двух долей с объединённой дисперсией."""
    control = _sample(control, "control")
    treatment = _sample(treatment, "treatment")
    if not (np.isin(control, [0, 1]).all() and np.isin(treatment, [0, 1]).all()):
        raise ValueError("Тест долей принимает только бинарные исходы 0/1")
    pooled = (np.sum(control) + np.sum(treatment)) / (len(control) + len(treatment))
    if pooled in (0, 1):
        return 1.0
    se = np.sqrt(pooled * (1 - pooled) * (1 / len(control) + 1 / len(treatment)))
    z = (np.mean(treatment) - np.mean(control)) / se
    return float(2 * norm.sf(abs(z)))
