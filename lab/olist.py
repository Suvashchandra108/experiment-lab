"""Case A: Olist marketplace metric tree and delivery diagnosis, in SQL (DuckDB).

python -m lab.olist  ->  cases/olist/results.json + charts in docs/img/
"""
import json
from pathlib import Path

import duckdb
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from lab.stats import two_proportion_test

GREY, ACCENT, RED = "#9aa0a6", "#1a73e8", "#c5221f"


def run() -> dict:
    con = duckdb.connect()
    con.execute(Path("sql/00_views.sql").read_text())
    q = lambda f: con.execute(Path(f"sql/{f}").read_text()).df()
    monthly, lateness, repeat, states = (q("01_metric_tree_monthly.sql"), q("02_review_by_lateness.sql"),
                                         q("03_repeat_after_first_order.sql"), q("04_late_by_state.sql"))
    tot = con.execute("""SELECT COUNT(*) n, COUNT(DISTINCT buyer_id) buyers, SUM(item_value) gmv,
                         AVG(CASE WHEN days_late>0 THEN 1 ELSE 0 END) late,
                         AVG(CASE WHEN days_late>0 THEN review_score END) late_review,
                         AVG(CASE WHEN days_late<=0 THEN review_score END) ontime_review,
                         MEDIAN(days_late) median_days_late FROM delivered""").df().iloc[0]
    on, late = repeat.iloc[0], repeat.iloc[1]
    t = two_proportion_test(int(on.repeat_buyers), int(on.buyers), int(late.repeat_buyers), int(late.buyers))
    m = monthly.copy()
    m["month"] = m.month.dt.strftime("%Y-%m")
    first, last = m[m.month == "2017-08"].iloc[0], m[m.month == "2018-08"].iloc[0]
    return {
        "delivered_orders": int(tot.n), "buyers": int(tot.buyers), "gmv_brl": round(float(tot.gmv)),
        "late_share": round(float(tot.late), 4),
        "avg_review_late": round(float(tot.late_review), 2), "avg_review_on_time": round(float(tot.ontime_review), 2),
        "median_days_vs_promise": float(tot.median_days_late),
        "yoy_aug": {k: round(float(last[k] / first[k] - 1), 3) for k in ("gmv", "buyers", "orders_per_buyer", "aov")},
        "monthly": m.round(4).to_dict(orient="records"),
        "review_by_lateness": lateness.drop(columns="sort_key").round(4).to_dict(orient="records"),
        "repeat": {"on_time_first_order": round(float(on.repeat_rate), 4), "late_first_order": round(float(late.repeat_rate), 4),
                   "buyers_on_time": int(on.buyers), "buyers_late": int(late.buyers),
                   "rel_diff_pct": round(t.rel_diff * 100, 1), "p_value": round(t.p_value, 4)},
        "late_by_state": states.round(4).to_dict(orient="records"),
    }


def charts(res: dict, outdir="docs/img") -> None:
    Path(outdir).mkdir(parents=True, exist_ok=True)
    # 1. Review score by lateness
    rows = res["review_by_lateness"]
    fig, ax = plt.subplots(figsize=(7.5, 3.4), dpi=150)
    names = [r["bucket"] for r in rows]
    vals = [r["avg_review"] for r in rows]
    colors = [GREY if "early" in n else RED for n in names]
    bars = ax.bar(names, vals, color=colors, width=0.62)
    for bar, r in zip(bars, rows):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.06, f'{r["avg_review"]:.2f}', ha="center", fontsize=9)
        ax.text(bar.get_x() + bar.get_width() / 2, 0.12, f'{r["orders"]:,}', ha="center", fontsize=7.5, color="white")
    ax.set_ylim(0, 5)
    ax.set_ylabel("Average review (1 to 5)")
    ax.set_title("Reviews collapse the moment an order misses its promised date", loc="left", fontsize=11)
    ax.tick_params(axis="x", labelsize=8)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig(f"{outdir}/olist-review-by-lateness.png")
    plt.close(fig)
    # 2. Late share and review by month
    m = res["monthly"]
    fig, ax = plt.subplots(figsize=(7.5, 3.2), dpi=150)
    x = [r["month"] for r in m]
    ax.bar(x, [r["late_share"] * 100 for r in m], color=[RED if r["late_share"] > 0.12 else GREY for r in m], width=0.7)
    ax.set_ylabel("Orders delivered late (%)")
    ax2 = ax.twinx()
    ax2.plot(x, [r["avg_review"] for r in m], color=ACCENT, marker="o", ms=3)
    ax2.set_ylim(3.6, 4.5)
    ax2.set_ylabel("Average review", color=ACCENT)
    ax.set_xticks(range(len(x)), [s[2:] for s in x], rotation=60, fontsize=7)
    ax.set_title("Late-delivery spikes (Nov 2017, Feb-Mar 2018) drag the average review down", loc="left", fontsize=11)
    for a in (ax, ax2):
        a.spines["top"].set_visible(False)
    fig.tight_layout()
    fig.savefig(f"{outdir}/olist-late-by-month.png")
    plt.close(fig)


def main() -> None:
    res = run()
    Path("cases/olist/results.json").write_text(json.dumps(res, indent=2, default=str))
    charts(res)
    print(json.dumps({k: v for k, v in res.items() if k not in ("monthly", "late_by_state")}, indent=2, default=str))
    for r in res["late_by_state"][:6]:
        print(r)


if __name__ == "__main__":
    main()
