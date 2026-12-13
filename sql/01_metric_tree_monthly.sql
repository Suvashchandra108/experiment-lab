-- GMV = buyers x orders per buyer x average order value, by month.
-- Months before 2017 and after Aug 2018 are partial and excluded.
SELECT month,
       COUNT(DISTINCT buyer_id)                           AS buyers,
       COUNT(*) * 1.0 / COUNT(DISTINCT buyer_id)          AS orders_per_buyer,
       AVG(item_value)                                    AS aov,
       SUM(item_value)                                    AS gmv,
       AVG(CASE WHEN days_late > 0 THEN 1 ELSE 0 END)     AS late_share,
       AVG(review_score)                                  AS avg_review
FROM delivered
WHERE month BETWEEN DATE '2017-01-01' AND DATE '2018-08-01'
GROUP BY month ORDER BY month;
