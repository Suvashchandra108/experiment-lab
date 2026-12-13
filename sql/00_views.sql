-- One row per delivered order, with buyer, value, delivery timing and review.
CREATE OR REPLACE VIEW delivered AS
WITH items AS (
    SELECT order_id, SUM(price) AS item_value, SUM(freight_value) AS freight
    FROM read_parquet('data/olist/order_items.parquet') GROUP BY order_id
), reviews AS (
    SELECT order_id, AVG(review_score) AS review_score
    FROM read_parquet('data/olist/order_reviews.parquet') GROUP BY order_id
)
SELECT o.order_id,
       c.customer_unique_id AS buyer_id,
       c.customer_state AS state,
       CAST(o.order_purchase_timestamp AS TIMESTAMP) AS purchased_at,
       date_trunc('month', CAST(o.order_purchase_timestamp AS TIMESTAMP)) AS month,
       i.item_value, i.freight,
       r.review_score,
       date_diff('day', CAST(o.order_estimated_delivery_date AS TIMESTAMP),
                        CAST(o.order_delivered_customer_date AS TIMESTAMP)) AS days_late
FROM read_parquet('data/olist/orders.parquet') o
JOIN read_parquet('data/olist/customers.parquet') c USING (customer_id)
JOIN items i USING (order_id)
LEFT JOIN reviews r USING (order_id)
WHERE o.order_status = 'delivered' AND o.order_delivered_customer_date IS NOT NULL;
