"""Case B: read out the Cookie Cats gate experiment (gate at level 30 vs 40).

python -m lab.cookie_cats  ->  cases/cookie-cats/results.json + charts in docs/img/
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

from lab.stats import bootstrap_diff, sample_size_per_arm, srm_check, two_proportion_test

GREY, ACCENT = "#9aa0a6", "#1a73e8"


def load(path="data/cookie_cats.csv") -> pd.DataFrame:
    return pd.read_csv(path)


def analyse(d: pd.DataFrame) -> dict:
    a, b = d[d.version == "gate_30"], d[d.version == "gate_40"]
    out = {"n": {"gate_30": len(a), "gate_40": len(b)},
           "srm_p_value": srm_check(len(a), len(b))}
    for m in ("retention_1", "retention_7"):
        t = two_proportion_test(int(a[m].sum()), len(a), int(b[m].sum()), len(b))
        boot = bootstrap_diff(a[m].to_numpy(float), b[m].to_numpy(float))
        out[m] = {"gate_30": round(t.p_a, 4), "gate_40": round(t.p_b, 4),
                  "diff_pts": round(t.diff * 100, 2), "rel_diff_pct": round(t.rel_diff * 100, 1),
                  "ci95_pts": [round(t.ci_low * 100, 2), round(t.ci_high * 100, 2)],
                  "p_value": round(t.p_value, 4),
                  "prob_gate_30_better": round(float((boot < 0).mean()), 3)}
    # Guardrail/engagement: game rounds are heavy-tailed, so compare medians and use Mann-Whitney.
    out["game_rounds"] = {"median_gate_30": float(a.sum_gamerounds.median()),
                          "median_gate_40": float(b.sum_gamerounds.median()),
                          "mann_whitney_p": round(float(stats.mannwhitneyu(a.sum_gamerounds, b.sum_gamerounds).pvalue), 4),
                          "max": int(d.sum_gamerounds.max()),
                          "never_played_share": round(float((d.sum_gamerounds == 0).mean()), 4)}
    # Was the test big enough? MDE the plan should have targeted: 1 point on day-7 retention.
    base7 = out["retention_7"]["gate_30"]
    out["planned_n_per_arm_for_1pt_day7"] = sample_size_per_arm(base7, -0.01)
    return out


def charts(d: pd.DataFrame, res: dict, outdir="docs/img") -> None:
    Path(outdir).mkdir(parents=True, exist_ok=True)
    a, b = d[d.version == "gate_30"], d[d.version == "gate_40"]
    fig, ax = plt.subplots(figsize=(7.5, 2.6), dpi=150)
    for m, label, y in (("retention_1", "Day-1 retention", 1), ("retention_7", "Day-7 retention", 0)):
        boot = bootstrap_diff(a[m].to_numpy(float), b[m].to_numpy(float)) * 100
        lo, hi = np.percentile(boot, [2.5, 97.5])
        mid = res[m]["diff_pts"]
        ax.plot([lo, hi], [y, y], color=ACCENT, lw=3, solid_capstyle="round")
        ax.plot(mid, y, "o", color=ACCENT, ms=8)
        ax.text(hi + 0.08, y, f"{mid:+.2f} pts  (95% CI {lo:+.2f} to {hi:+.2f})", va="center", fontsize=9)
    ax.axvline(0, color=GREY, lw=1, ls="--")
    ax.set_yticks([0, 1], ["Day-7 retention", "Day-1 retention"])
    ax.set_xlim(-2.0, 1.6)
    ax.set_ylim(-0.6, 1.6)
    ax.set_xlabel("gate_40 minus gate_30, percentage points")
    ax.set_title("Moving the gate to level 40 lowers retention; the day-7 drop is clear", loc="left", fontsize=11)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig(f"{outdir}/cookie-cats-effects.png")
    plt.close(fig)


def main() -> None:
    d = load()
    res = analyse(d)
    Path("cases/cookie-cats/results.json").write_text(json.dumps(res, indent=2))
    charts(d, res)
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
