# Experiment plan: risk-adjusted delivery promises

| | |
| --- | --- |
| Hypothesis | If high-risk orders get a realistic promised date, fewer of them will arrive "late", review scores will rise, and checkout conversion will not fall by more than 1 point. |
| Unit | Order (randomised at checkout by buyer, so one buyer always sees the same rule) |
| Population | Orders shipping to the 5 states with the highest late share, plus all orders in peak weeks |
| Control | Today's estimated delivery date |
| Treatment | Estimated date + a buffer from a lateness model (state × seller × week), capped at +5 days |

## Metrics

| Role | Metric | Baseline | Smallest change worth detecting |
| --- | --- | --- | --- |
| Primary | Share of orders delivered after the promised date | 6.8% (12% in target states) | -2 points |
| Secondary | Share of 1 to 2 star reviews | 12.8% | -1 point |
| Guardrail | Checkout conversion | from the platform | must not drop by more than 1 point |
| Guardrail | Median promised days shown at checkout | today's value | report only |

## Size and duration

Using this repo's calculator (`lab/stats.py`, α = 0.05, power = 0.8):

- **Primary (late share 6.8% → 4.8%):** 2,133 orders per arm. At about 220 delivered orders a day (2018 volume) and 100% of eligible traffic, that is **about 20 days**.
- **Secondary (bad reviews 12.8% → 11.8%):** 16,933 per arm, which would take about 5 months at this volume. So reviews are a directional read, not a decision metric, at Olist's 2018 scale.

The plan runs for **3 full weeks** (to cover weekly cycles) and is not stopped early on a good-looking day.

## Decision rules

- **Ship** if late share falls with a 95% interval entirely below zero **and** the conversion guardrail holds.
- **Iterate** (shorter buffer) if late share falls but conversion drops by more than 1 point.
- **Stop** if late share doesn't move: the problem is operational, go to option C.
- Before reading any result: check the arm split for sample ratio mismatch.
