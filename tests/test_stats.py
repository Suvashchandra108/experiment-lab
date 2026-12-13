import numpy as np
import pytest

from lab.stats import bootstrap_diff, duration_days, sample_size_per_arm, srm_check, two_proportion_test


def test_sample_size_matches_textbook():
    # 10% -> 12% at alpha .05, power .8 is ~3,841 per arm (standard formula)
    assert 3800 <= sample_size_per_arm(0.10, 0.02) <= 3900


def test_sample_size_grows_as_mde_shrinks():
    assert sample_size_per_arm(0.2, 0.01) > sample_size_per_arm(0.2, 0.02) * 3.5


def test_two_proportion_no_difference():
    t = two_proportion_test(500, 1000, 500, 1000)
    assert t.diff == 0 and t.p_value == pytest.approx(1.0)
    assert t.ci_low < 0 < t.ci_high


def test_two_proportion_detects_big_difference():
    t = two_proportion_test(100, 1000, 200, 1000)
    assert t.p_value < 1e-6 and t.ci_low > 0


def test_srm():
    assert srm_check(5000, 5000) == pytest.approx(1.0)
    assert srm_check(44700, 45489) < 0.01


def test_bootstrap_centered():
    a = np.r_[np.ones(300), np.zeros(700)]
    b = np.r_[np.ones(400), np.zeros(600)]
    d = bootstrap_diff(a, b, 2000)
    assert 0.07 < d.mean() < 0.13


def test_duration():
    assert duration_days(10_000, 1_000) == 20
    with pytest.raises(ValueError):
        sample_size_per_arm(0.99, 0.05)
