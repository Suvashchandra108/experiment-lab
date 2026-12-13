# Olist metric tree: where GMV growth comes from

**GMV grew 51% from August 2017 to August 2018, and all of it came from new buyers.** Orders per buyer and average order value did not move, and only 3% of buyers ever order twice. Growth is being bought, not compounded.

```mermaid
flowchart LR
    GMV["GMV<br/>R$13.2M delivered<br/>+51% YoY (Aug)"]
    B["Buyers<br/>93,350<br/>+53% YoY"]
    F["Orders per buyer<br/>1.03 lifetime<br/>-1% YoY"]
    A["Average order value<br/>R$137<br/>0% YoY"]
    N["New buyers<br/>(marketing, SEO, partner marketplaces)"]
    R["Repeat buyers<br/>3.0% ever reorder"]
    E["Experience drivers"]
    L["Delivered on promise<br/>93.2%"]
    S["Review score<br/>4.29 on time, 2.27 late"]
    GMV -->|×| B
    GMV -->|×| F
    GMV -->|×| A
    B --> N
    B --> R
    F --> R
    R --> E
    E --> L
    E --> S
```

| Node | Value | How it is measured | SQL |
| --- | --- | --- | --- |
| GMV | R$13.2M over Jan 2017 to Aug 2018 | Sum of item prices on delivered orders (freight excluded) | [`01_metric_tree_monthly.sql`](../../sql/01_metric_tree_monthly.sql) |
| Buyers | 93,350 | Distinct `customer_unique_id` with a delivered order | same |
| Orders per buyer | 1.03 | Delivered orders ÷ buyers | same |
| AOV | about R$137 | Item value per delivered order | same |
| On-promise delivery | 93.2% | Delivered on or before the estimated date | [`02_review_by_lateness.sql`](../../sql/02_review_by_lateness.sql) |
| Repeat rate | 3.0% (on time) vs 2.5% (late first order) | Buyers with 2+ delivered orders, split by whether their first order was late | [`03_repeat_after_first_order.sql`](../../sql/03_repeat_after_first_order.sql) |

**Year-on-year, August 2017 vs August 2018:** GMV +51.2%, buyers +53.4%, orders per buyer -1.2%, AOV -0.2%.

## Why this tree

A marketplace PM usually owns one branch. If the only branch that moves is "new buyers", the business depends on acquisition spend. The repeat branch is tiny but it is the one the product team controls, and the first driver it hits is whether the order arrived when promised. That is the subject of the [diagnosis memo](diagnosis-memo.md).
