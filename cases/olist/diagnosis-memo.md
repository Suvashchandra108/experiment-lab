# Memo: late deliveries are Olist's quality problem, and they are predictable

**To:** Head of Marketplace · **From:** Suvash Chandra Yadav · **Data:** 96,470 delivered Olist orders, Jan 2017 to Aug 2018 ([public dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce))

## Bottom line

**6.8% of orders arrive after the promised date, and those orders average 2.27 stars against 4.29 for on-time orders.** Lateness is concentrated in a few months and a few states, so it can be predicted and managed. I recommend testing risk-adjusted delivery promises in the worst lanes, with checkout conversion as the guardrail ([experiment plan](experiment-plan.md)).

![Average review by days late](../../docs/img/olist-review-by-lateness.png)

## What the data shows

1. **The review cliff is at the promised date, not at slow delivery.** Orders arriving 0 to 4 days early score 4.12; orders 1 to 3 days late score 3.29. By 4 to 7 days late, 68% of reviews are 1 or 2 stars.
2. **Promises are padded on average but miss badly in the tail.** The median order arrives 12 days early, yet 6.8% are late. One fixed padding rule is both too cautious for most orders and too optimistic for some.
3. **Lateness spikes with demand.** Late share hit 12.4% in November 2017 (Black Friday), then 14.1% in February and 19.0% in March 2018. The monthly average review fell from 4.31 to 3.81 at the worst point.
4. **It is concentrated by destination.** Among states with 1,000+ orders, Ceará (13.8%), Bahia (12.2%) and Rio de Janeiro (12.1%) are late about 3 times as often as São Paulo (4.5%).
5. **Late first orders come back less.** Buyers whose first order was late reorder 2.5% of the time vs 3.0% (-18% relative, p = 0.016). This is observational, so part of it may be other differences between these buyers. It is the right signal to test, not proof.

![Late share and review by month](../../docs/img/olist-late-by-month.png)

## Options

| Option | Upside | Cost / risk |
| --- | --- | --- |
| A. Risk-adjusted promise dates for high-risk lanes and peak weeks | Cheap, fast to ship, attacks the review cliff directly | A later promise may lower checkout conversion: must be tested |
| B. Proactive "your order is running late" message with a new date | Turns a surprise into a managed delay | Does not prevent lateness; needs reliable tracking events |
| C. Carrier and seller SLAs for the worst lanes | Fixes the cause | Slow, needs operations and commercial work |

**Recommendation:** run A as an experiment now, design B in parallel, and take the state-level evidence to operations for C.

## What I would want next

- Checkout conversion by displayed delivery date (not in the public data), to size the risk of option A.
- Seller-level lateness, to see whether a few sellers drive the tail.
