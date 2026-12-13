"""Small, dependency-light statistics for product experiments."""
from dataclasses import dataclass
from math import ceil, sqrt

import numpy as np
from scipy import stats


@dataclass
class PropTest:
    p_a: float
    p_b: float
    diff: float          # p_b - p_a, absolute
    rel_diff: float      # (p_b - p_a) / p_a
    ci_low: float        # 95% CI of diff
    ci_high: float
    z: float
    p_value: float


def two_proportion_test(x_a: int, n_a: int, x_b: int, n_b: int, alpha: float = 0.05) -> PropTest:
    """Two-sided z-test for a difference in conversion rates (pooled SE for the test,
    unpooled SE for the confidence interval)."""
    p_a, p_b = x_a / n_a, x_b / n_b
    pooled = (x_a + x_b) / (n_a + n_b)
    se_pool = sqrt(pooled * (1 - pooled) * (1 / n_a + 1 / n_b))
    z = (p_b - p_a) / se_pool
    se = sqrt(p_a * (1 - p_a) / n_a + p_b * (1 - p_b) / n_b)
    zc = stats.norm.ppf(1 - alpha / 2)
    d = p_b - p_a
    return PropTest(p_a, p_b, d, d / p_a, d - zc * se, d + zc * se, z, 2 * stats.norm.sf(abs(z)))


def bootstrap_diff(a: np.ndarray, b: np.ndarray, n_boot: int = 5000, seed: int = 0) -> np.ndarray:
    """Bootstrap distribution of mean(b) - mean(a)."""
    rng = np.random.default_rng(seed)
    ia = rng.integers(0, len(a), (n_boot, len(a)))
    ib = rng.integers(0, len(b), (n_boot, len(b)))
    return b[ib].mean(1) - a[ia].mean(1)


def srm_check(n_a: int, n_b: int, expected_share_a: float = 0.5) -> float:
    """Sample-ratio-mismatch p-value (chi-square goodness of fit)."""
    total = n_a + n_b
    exp = [total * expected_share_a, total * (1 - expected_share_a)]
    return float(stats.chisquare([n_a, n_b], exp).pvalue)


def sample_size_per_arm(baseline: float, mde_abs: float, alpha: float = 0.05, power: float = 0.8) -> int:
    """Users per arm to detect an absolute change `mde_abs` in a rate, two-sided test."""
    p1, p2 = baseline, baseline + mde_abs
    if not (0 < p1 < 1 and 0 < p2 < 1):
        raise ValueError("rates must be between 0 and 1")
    za, zb = stats.norm.ppf(1 - alpha / 2), stats.norm.ppf(power)
    pbar = (p1 + p2) / 2
    num = (za * sqrt(2 * pbar * (1 - pbar)) + zb * sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2
    return ceil(num / mde_abs ** 2)


def duration_days(n_per_arm: int, daily_eligible: int, arms: int = 2, share_in_test: float = 1.0) -> int:
    return ceil(n_per_arm * arms / (daily_eligible * share_in_test))
