-- 1. Total marketplace transaction value
SELECT SUM(transaction_value) AS gmv FROM delivered_orders;

-- 2. Order status mix
SELECT order_status, COUNT(*) AS orders FROM fact_orders GROUP BY order_status;

-- 3. Average order value
SELECT AVG(transaction_value) AS aov FROM delivered_orders;

-- 4. Monthly sales
SELECT purchase_month,SUM(transaction_value) AS gmv FROM delivered_orders GROUP BY purchase_month ORDER BY purchase_month;

-- 5. Month over month growth
WITH m AS (SELECT purchase_month,SUM(transaction_value) AS gmv FROM delivered_orders GROUP BY purchase_month), p AS (SELECT m.*,LAG(gmv) OVER (ORDER BY purchase_month) AS prev FROM m) SELECT *, (gmv-prev)/NULLIF(prev,0) AS growth FROM p;

-- 6. Repeat purchase rate
SELECT AVG(CASE WHEN frequency>1 THEN 1.0 ELSE 0.0 END) AS repeat_rate FROM customer_analytics;

-- 7. High frequency buyers
SELECT customer_unique_id,frequency FROM customer_analytics WHERE frequency>1 ORDER BY frequency DESC;

-- 8. Customer ranking
SELECT customer_unique_id,monetary,RANK() OVER (ORDER BY monetary DESC) AS value_rank FROM customer_analytics;

-- 9. Category ranking
SELECT category,SUM(price) AS merchandise_value,DENSE_RANK() OVER (ORDER BY SUM(price) DESC) AS category_rank FROM delivered_items GROUP BY category;

-- 10. Top sellers
SELECT seller_id,SUM(price) AS merchandise_value FROM delivered_items GROUP BY seller_id ORDER BY merchandise_value DESC LIMIT 20;

-- 11. Regional value
SELECT customer_state,SUM(transaction_value) AS gmv FROM delivered_orders GROUP BY customer_state ORDER BY gmv DESC;

-- 12. Segment contribution
SELECT segment,COUNT(*) AS customers,SUM(monetary) AS gmv FROM customer_analytics GROUP BY segment;

-- 13. Inactivity risk
SELECT risk,COUNT(*) AS customers,SUM(monetary) AS historical_value FROM customer_analytics GROUP BY risk;

-- 14. Delivery satisfaction
SELECT on_time,AVG(review_score) AS rating,COUNT(review_score) AS rated FROM delivered_orders WHERE on_time IS NOT NULL GROUP BY on_time;

-- 15. Delivery duration
SELECT customer_state,AVG(delivery_days) AS days FROM delivered_orders GROUP BY customer_state;

-- 16. Cancellation rate
SELECT customer_state,AVG(CASE WHEN order_status='canceled' THEN 1.0 ELSE 0.0 END) AS rate FROM fact_orders GROUP BY customer_state;

-- 17. Payment methods
SELECT p.payment_type,SUM(p.payment_value) AS value FROM payments p INNER JOIN delivered_orders o ON p.order_id=o.order_id GROUP BY p.payment_type;

-- 18. Missing payments
SELECT o.order_id FROM fact_orders o LEFT JOIN payments p ON o.order_id=p.order_id WHERE p.order_id IS NULL;

-- 19. Freight burden
SELECT category,SUM(freight_value)/NULLIF(SUM(price),0) AS freight_ratio FROM delivered_items GROUP BY category;

-- 20. Repeat intervals
WITH x AS (SELECT customer_unique_id,order_purchase_timestamp,LAG(order_purchase_timestamp) OVER(PARTITION BY customer_unique_id ORDER BY order_purchase_timestamp,order_id) AS prev FROM delivered_orders) SELECT AVG(DATEDIFF(order_purchase_timestamp,prev)) AS avg_gap FROM x WHERE prev IS NOT NULL;

-- 21. New vs repeat order value
WITH x AS (SELECT transaction_value,ROW_NUMBER() OVER(PARTITION BY customer_unique_id ORDER BY order_purchase_timestamp,order_id) AS seq FROM delivered_orders) SELECT CASE WHEN seq=1 THEN 'First' ELSE 'Repeat' END AS kind,SUM(transaction_value) AS gmv FROM x GROUP BY kind;

-- 22. Running transaction value
WITH m AS (SELECT purchase_month,SUM(transaction_value) AS gmv FROM delivered_orders GROUP BY purchase_month) SELECT *,SUM(gmv) OVER(ORDER BY purchase_month) AS cumulative FROM m;

-- 23. Next month sales
WITH m AS (SELECT purchase_month,SUM(transaction_value) AS gmv FROM delivered_orders GROUP BY purchase_month) SELECT *,LEAD(gmv) OVER(ORDER BY purchase_month) AS next_month FROM m;

-- 24. Large categories
SELECT category,SUM(price) AS value FROM delivered_items GROUP BY category HAVING SUM(price)>100000;

-- 25. Above average customers
SELECT customer_unique_id,monetary FROM customer_analytics WHERE monetary>(SELECT AVG(monetary) FROM customer_analytics);

-- 26. Cohort retention
SELECT cohort,age,retention_rate FROM cohort_retention ORDER BY cohort,age;

-- 27. Customer concentration
WITH x AS (SELECT monetary,ROW_NUMBER() OVER(ORDER BY monetary DESC,customer_unique_id) AS rn,COUNT(*) OVER() AS n FROM customer_analytics) SELECT SUM(CASE WHEN rn<=CEIL(n*0.2) THEN monetary ELSE 0 END)/SUM(monetary) AS top_share FROM x;

-- 28. Seller delivery performance
SELECT seller_id,AVG(on_time) AS item_weighted_on_time FROM delivered_items GROUP BY seller_id HAVING COUNT(*)>=30;