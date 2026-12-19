# Data dictionary
Source schema and observed types; missing values retained unless documented.
## categories
| Field | Sample-inferred type |
|---|---|
| category | object |
| price | float64 |
## cohort_matrix
| Field | Sample-inferred type |
|---|---|
| cohort | object |
| 0 | float64 |
| 1 | float64 |
| 2 | float64 |
| 3 | float64 |
| 4 | float64 |
| 5 | float64 |
| 6 | float64 |
| 7 | float64 |
| 8 | float64 |
| 9 | float64 |
| 10 | float64 |
| 11 | float64 |
| 12 | float64 |
| 13 | float64 |
| 14 | float64 |
| 15 | float64 |
| 16 | float64 |
| 17 | float64 |
| 19 | float64 |
| 20 | float64 |
## cohort_retention
| Field | Sample-inferred type |
|---|---|
| cohort | object |
| age | int64 |
| retention_rate | float64 |
## customer_analytics
| Field | Sample-inferred type |
|---|---|
| customer_unique_id | object |
| last_purchase | object |
| first_purchase | object |
| frequency | int64 |
| monetary | float64 |
| recency | int64 |
| risk | object |
| segment | object |
## dim_customers
| Field | Sample-inferred type |
|---|---|
| customer_id | object |
| customer_unique_id | object |
| customer_zip_code_prefix | int64 |
| customer_city | object |
| customer_state | object |
## dim_products
| Field | Sample-inferred type |
|---|---|
| product_id | object |
| product_category_name | object |
| product_name_lenght | float64 |
| product_description_lenght | float64 |
| product_photos_qty | float64 |
| product_weight_g | float64 |
| product_length_cm | float64 |
| product_height_cm | float64 |
| product_width_cm | float64 |
| product_category_name_english | object |
| category | object |
## dim_sellers
| Field | Sample-inferred type |
|---|---|
| seller_id | object |
| seller_zip_code_prefix | int64 |
| seller_city | object |
| seller_state | object |
## fact_items
| Field | Sample-inferred type |
|---|---|
| order_id | object |
| order_item_id | int64 |
| product_id | object |
| seller_id | object |
| shipping_limit_date | object |
| price | float64 |
| freight_value | float64 |
| category | object |
| order_status | object |
| purchase_month | object |
| customer_unique_id | object |
| customer_state | object |
| on_time | float64 |
| review_score | float64 |
## fact_orders
| Field | Sample-inferred type |
|---|---|
| order_id | object |
| customer_id | object |
| order_status | object |
| order_purchase_timestamp | object |
| order_approved_at | object |
| order_delivered_carrier_date | object |
| order_delivered_customer_date | object |
| order_estimated_delivery_date | object |
| customer_unique_id | object |
| customer_zip_code_prefix | int64 |
| customer_city | object |
| customer_state | object |
| transaction_value | float64 |
| review_score | float64 |
| delivery_days | float64 |
| on_time | float64 |
| purchase_month | object |
## geo_zip
| Field | Sample-inferred type |
|---|---|
| geolocation_zip_code_prefix | int64 |
| geolocation_lat | float64 |
| geolocation_lng | float64 |
## monthly
| Field | Sample-inferred type |
|---|---|
| month | object |
| transaction_value | float64 |
| orders | int64 |
| customers | int64 |
| mom_growth | float64 |
## payments
| Field | Sample-inferred type |
|---|---|
| order_id | object |
| payment_sequential | int64 |
| payment_type | object |
| payment_installments | int64 |
| payment_value | float64 |
## segments
| Field | Sample-inferred type |
|---|---|
| segment | object |
| customers | int64 |
| transaction_value | float64 |