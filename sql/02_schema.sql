ALTER TABLE fact_orders MODIFY order_id VARCHAR(32) NOT NULL, ADD PRIMARY KEY(order_id), MODIFY customer_unique_id VARCHAR(32), ADD INDEX ix_customer(customer_unique_id), MODIFY purchase_month VARCHAR(7), ADD INDEX ix_month(purchase_month);
ALTER TABLE dim_products MODIFY product_id VARCHAR(32) NOT NULL, ADD PRIMARY KEY(product_id);
ALTER TABLE dim_sellers MODIFY seller_id VARCHAR(32) NOT NULL, ADD PRIMARY KEY(seller_id);
ALTER TABLE dim_customers MODIFY customer_id VARCHAR(32) NOT NULL, ADD PRIMARY KEY(customer_id);
ALTER TABLE fact_orders MODIFY customer_id VARCHAR(32) NOT NULL, ADD FOREIGN KEY(customer_id) REFERENCES dim_customers(customer_id);
ALTER TABLE fact_items MODIFY order_id VARCHAR(32) NOT NULL, MODIFY product_id VARCHAR(32) NOT NULL, MODIFY seller_id VARCHAR(32) NOT NULL, ADD PRIMARY KEY(order_id,order_item_id), ADD FOREIGN KEY(order_id) REFERENCES fact_orders(order_id), ADD FOREIGN KEY(product_id) REFERENCES dim_products(product_id), ADD FOREIGN KEY(seller_id) REFERENCES dim_sellers(seller_id);
ALTER TABLE payments MODIFY order_id VARCHAR(32) NOT NULL, ADD PRIMARY KEY(order_id,payment_sequential), ADD FOREIGN KEY(order_id) REFERENCES fact_orders(order_id);
