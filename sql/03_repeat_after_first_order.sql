-- Do buyers whose FIRST order arrived late come back less?
WITH ranked AS (
    SELECT *, ROW_NUMBER() OVER (PARTITION BY buyer_id ORDER BY purchased_at) AS n,
              COUNT(*) OVER (PARTITION BY buyer_id) AS total_orders
    FROM delivered
)
SELECT days_late > 0                                   AS first_order_late,
       COUNT(*)                                        AS buyers,
       SUM(CASE WHEN total_orders > 1 THEN 1 ELSE 0 END) AS repeat_buyers,
       AVG(CASE WHEN total_orders > 1 THEN 1 ELSE 0 END) AS repeat_rate
FROM ranked WHERE n = 1
GROUP BY 1 ORDER BY 1;
