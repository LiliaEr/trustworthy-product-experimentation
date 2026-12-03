"""Планирование теста двух долей при равных размерах групп."""

import math

from scipy.stats import norm


def sample_size_proportions(baseline, mde, alpha=0.05, power=0.8):
    """Размер одной группы для двустороннего теста, MDE задан в долях.

    Дисперсия объединена при H0 и раздельна при H1.
    Используется нормальная аппроксимация; результат округляется вверх.
    """
    alternative = baseline + mde
    if not (0 < baseline < 1 and 0 < alternative < 1 and mde != 0):
        raise ValueError("Доли должны быть в (0, 1), MDE должен отличаться от нуля")
    if not (0 < alpha < 1 and 0 < power < 1):
        raise ValueError("Уровень значимости и мощность должны быть в (0, 1)")

    pooled = (baseline + alternative) / 2
    null_variance = 2 * pooled * (1 - pooled)
    alternative_variance = baseline * (1 - baseline) + alternative * (1 - alternative)
    numerator = (
        norm.ppf(1 - alpha / 2) * math.sqrt(null_variance)
        + norm.ppf(power) * math.sqrt(alternative_variance)
    )
    return math.ceil(numerator**2 / mde**2)
