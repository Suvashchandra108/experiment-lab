# Experiment Lab

**Two product decisions made from real data, and the toolkit behind them.**

- **Olist (e-commerce marketplace):** GMV grew 51% in a year, but only because of new buyers; just 3% of buyers ever reorder. The biggest product-side drag on repeat purchase is late delivery: 6.8% of orders miss their promised date and score 2.27 stars against 4.29. **Recommendation: test risk-adjusted delivery promises in the worst lanes.**
- **Cookie Cats (mobile game A/B test, 90,189 players):** moving the gate from level 30 to level 40 cut day-7 retention by 0.82 points (95% CI -1.33 to -0.31). **Decision: keep the gate at 30**, after checking a sample ratio mismatch the test has (p = 0.009).

![Olist: average review by days late](docs/img/olist-review-by-lateness.png)

## What's inside

| Case | Deliverables |
| --- | --- |
| **A. Olist marketplace** | [Metric tree](cases/olist/metric-tree.md) · [Diagnosis memo](cases/olist/diagnosis-memo.md) · [Experiment plan](cases/olist/experiment-plan.md) · [SQL](sql/) |
| **B. Cookie Cats gate test** | [Experiment plan](cases/cookie-cats/experiment-plan.md) · [Readout](cases/cookie-cats/readout.md) |
| **Toolkit** | [`lab/stats.py`](lab/stats.py): sample size, test duration, two-proportion test, bootstrap, SRM check · [Streamlit app](app.py) |

## How I worked

1. **Start from the business question**, not the data: "why isn't growth compounding?" and "should we ship this change?".
2. **Break the goal metric into drivers** (GMV = buyers × orders per buyer × order value) and find the branch that moved, or didn't.
3. **Write the experiment plan before reading results:** hypothesis, primary metric, guardrails, sample size, decision rule.
4. **Check the test is healthy** (sample ratio, outliers) before trusting the numbers.
5. **Write the decision first**, then the evidence, then the caveats and the next test.

## Highlights

- Late orders are predictable: Ceará, Bahia and Rio de Janeiro are late about 3 times as often as São Paulo, and late share hit 19% in March 2018.
- Buyers whose first order was late reorder 18% less (2.5% vs 3.0%, p = 0.016).
- The Olist test plan uses late share as the primary metric because review score would need about 5 months at 2018 volume; late share needs about 3 weeks.
- The Cookie Cats readout flags a sample ratio mismatch that most write-ups of this public dataset miss.

![Cookie Cats: effect on retention](docs/img/cookie-cats-effects.png)

## The toolkit app

Plan a test (sample size, days to run, and how both change with the effect size), check the split, and read out a result with a confidence interval and a plain-English verdict.

![Sample size planner](docs/img/app-plan.png)

## Run it

```bash
pip install -r requirements.txt
python -m lab.olist          # Case A: runs the SQL, writes results + charts
python -m lab.cookie_cats    # Case B
python -m pytest -q
streamlit run app.py
```

## Repo map

```
sql/      metric queries (DuckDB over Parquet)
lab/      stats toolkit and the two case pipelines
cases/    memos, plans and readouts
data/     Olist (slimmed) and Cookie Cats data, see data/SOURCES.md
app.py    Streamlit toolkit
```

Data: Olist dataset (CC BY-NC-SA 4.0) and the Cookie Cats A/B test data. Details in [data/SOURCES.md](data/SOURCES.md). Independent portfolio project.
