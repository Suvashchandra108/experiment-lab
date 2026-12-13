# Readout: keep the gate at level 30

**Decision: don't ship `gate_40`.** Day-7 retention fell by 0.82 points (19.02% → 18.20%, 95% CI -1.33 to -0.31, p = 0.002), and there is a 99.9% bootstrap probability that level 30 is better. **One caveat before this is final:** the arms are 44,700 vs 45,489 players, which is unlikely under a 50/50 split (SRM p = 0.009). The assignment logs need checking.

![Effect of gate_40 on retention](../../docs/img/cookie-cats-effects.png)

## Results

| Metric | gate_30 | gate_40 | Difference | 95% CI | p |
| --- | --- | --- | --- | --- | --- |
| Day-7 retention (primary) | 19.02% | 18.20% | **-0.82 pts** (-4.3%) | -1.33 to -0.31 | 0.002 |
| Day-1 retention | 44.82% | 44.23% | -0.59 pts (-1.3%) | -1.24 to +0.06 | 0.074 |
| Median game rounds | 17 | 16 | -1 | | 0.050 (Mann-Whitney) |
| Players | 44,700 | 45,489 | | | SRM p = 0.009 |

## How to read this

1. **The primary metric moved the wrong way, and clearly.** The whole interval is below zero and below the -0.5 point line set in the [plan](experiment-plan.md).
2. **Day 1 barely moves, as expected.** Most players haven't reached level 30 on day 1, so the gate can't affect them yet. That is why day 7 was the primary metric.
3. **Why might a later gate hurt?** A likely reason is that the gate forces a break, and a break keeps the game fresh. Moving it later lets players binge and burn out. This is a hypothesis for the next test, not a finding.
4. **The split is off.** 789 more players landed in `gate_40` than in `gate_30`, a gap a fair 50/50 split produces less than 1% of the time. Common causes are a bug in assignment, players re-installing, or a logging difference between arms. If the extra players are, say, re-installers who churn fast, they could exaggerate the drop. The direction is consistent across both retention metrics and the effect is large compared to that imbalance, so the decision is unlikely to flip, but I would not publish the exact number until the logs are checked.
5. **Data quality:** one player logged 49,854 rounds in 14 days (likely a bot or test account), and 4.4% never played a round. Medians and proportion metrics are robust to both.

## Next

- Check the assignment logs for the SRM cause.
- Test the reverse idea: a gate at level 20, or a softer gate (shorter wait), with day-7 and day-30 retention and in-app purchases.
