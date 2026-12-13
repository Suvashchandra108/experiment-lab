from lab.cookie_cats import analyse, load
from lab.olist import run


def test_cookie_cats_readout():
    r = analyse(load())
    assert r["n"] == {"gate_30": 44700, "gate_40": 45489}
    assert r["retention_7"]["diff_pts"] < 0 and r["retention_7"]["ci95_pts"][1] < 0
    assert r["srm_p_value"] < 0.01


def test_olist_diagnosis():
    r = run()
    assert r["delivered_orders"] > 95000
    assert r["avg_review_late"] < r["avg_review_on_time"] - 1.5
    assert abs(r["yoy_aug"]["aov"]) < 0.05
