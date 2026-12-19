SELECT COUNT(*) total, COUNT(DISTINCT order_id) unique_orders FROM fact_orders;
SELECT COUNT(*) orphan_items FROM fact_items i LEFT JOIN fact_orders o ON i.order_id=o.order_id WHERE o.order_id IS NULL;
SELECT SUM(transaction_value) fact_total FROM fact_orders;
SELECT SUM(payment_value) payment_total FROM payments;
