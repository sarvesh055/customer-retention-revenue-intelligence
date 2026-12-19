# DAX measures
Import CSVs with table names as shown. Set numeric and date types explicitly. Create calculated column `Purchase Date = DATEVALUE(fact_orders[order_purchase_timestamp])` after parsing timestamp as Date/Time in Power Query.

```dax
Date = CALENDAR(MIN(fact_orders[Purchase Date]), MAX(fact_orders[Purchase Date]))
```
Mark Date as date table; relate Date[Date] to fact_orders[Purchase Date] single direction. Relate fact_orders[order_id] to fact_items[order_id] single direction. Customer analytics and cohort are independent snapshot tables; do not imply date filtering applies to them.

```dax
Orders = DISTINCTCOUNT(fact_orders[order_id])
Customers = DISTINCTCOUNT(fact_orders[customer_unique_id])
Delivered Orders = CALCULATE([Orders], fact_orders[order_status] = "delivered")
Transaction Value = CALCULATE(SUM(fact_orders[transaction_value]), fact_orders[order_status] = "delivered")
Known Paid Orders = CALCULATE(COUNT(fact_orders[transaction_value]), fact_orders[order_status] = "delivered")
AOV = DIVIDE([Transaction Value], [Known Paid Orders])
Delivered Customers = CALCULATE([Customers], fact_orders[order_status] = "delivered")
Value Per Customer = DIVIDE([Transaction Value], [Delivered Customers])
Purchase Frequency = DIVIDE([Delivered Orders], [Delivered Customers])
Previous Month = CALCULATE([Transaction Value], DATEADD('Date'[Date], -1, MONTH))
MoM Growth = DIVIDE([Transaction Value] - [Previous Month], [Previous Month])
Repeat Rate Snapshot = DIVIDE(CALCULATE(COUNTROWS(customer_analytics), customer_analytics[frequency] > 1), COUNTROWS(customer_analytics))
Cancellation Rate = DIVIDE(CALCULATE([Orders], fact_orders[order_status] = "canceled"), [Orders])
On Time Rate = CALCULATE(AVERAGE(fact_orders[on_time]), fact_orders[order_status] = "delivered")
Delivery Days = CALCULATE(AVERAGE(fact_orders[delivery_days]), fact_orders[order_status] = "delivered")
Review Score = CALCULATE(AVERAGE(fact_orders[review_score]), fact_orders[order_status] = "delivered")
Merchandise Value = CALCULATE(SUM(fact_items[price]), fact_items[order_status] = "delivered")
Freight = CALCULATE(SUM(fact_items[freight_value]), fact_items[order_status] = "delivered")
Historical Value = SUM(customer_analytics[monetary])
Snapshot Customers = COUNTROWS(customer_analytics)
Cohort Rate = MAX(cohort_retention[retention_rate])
```
Enter each measure separately. Cohort Rate only meaningful at cohort/age grain; disable matrix totals.
