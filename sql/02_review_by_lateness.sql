-- How the review score falls with delivery lateness (days vs the promised date).
SELECT CASE WHEN days_late <= -10 THEN '10+ days early'
            WHEN days_late <= -5  THEN '5-9 days early'
            WHEN days_late <= 0   THEN '0-4 days early'
            WHEN days_late <= 3   THEN '1-3 days late'
            WHEN days_late <= 7   THEN '4-7 days late'
            ELSE '8+ days late' END                         AS bucket,
       MIN(days_late)                                       AS sort_key,
       COUNT(*)                                             AS orders,
       AVG(review_score)                                    AS avg_review,
       AVG(CASE WHEN review_score <= 2 THEN 1 ELSE 0 END)   AS bad_review_share
FROM delivered WHERE review_score IS NOT NULL
GROUP BY bucket ORDER BY sort_key;
