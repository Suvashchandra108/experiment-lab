-- Where lateness concentrates (states with 1,000+ delivered orders).
SELECT state, COUNT(*) AS orders,
       AVG(CASE WHEN days_late > 0 THEN 1 ELSE 0 END) AS late_share,
       AVG(review_score) AS avg_review
FROM delivered GROUP BY state HAVING COUNT(*) >= 1000
ORDER BY late_share DESC;
