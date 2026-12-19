CREATE OR REPLACE VIEW delivered_orders AS SELECT * FROM fact_orders WHERE order_status='delivered';
CREATE OR REPLACE VIEW delivered_items AS SELECT * FROM fact_items WHERE order_status='delivered';
