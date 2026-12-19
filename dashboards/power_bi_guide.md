# Power BI Desktop construction
Use Get Data > Text/CSV for fact_orders, fact_items, customer_analytics, cohort_retention. Set IDs as text, timestamps as Date/Time, numeric metrics as decimal, age as integer; preserve blanks. Apply relationships and measures in dax_measures.md. Canvas 16:9, white background, navy headings, teal accents; top 15% cards, lower charts arranged in two columns. Use BRL currency and percentage formats. Sync date slicer only between order-based pages; snapshot pages use segment/risk slicers instead.

| Page | Visual / position | Fields / measures | Purpose |
|---|---|---|---|
| Executive | Top cards | Transaction Value, Orders, Customers, AOV | Scale |
| Executive | Left line | Date month / Transaction Value | Trends |
| Executive | Right bar | customer_state / Transaction Value | Region |
| Customer | Top cards | Snapshot Customers, Repeat Rate Snapshot | Loyalty |
| Customer | Left bar | segment / Snapshot Customers | Segment size |
| Customer | Right bar | segment / Historical Value | Value contribution |
| Retention | Left matrix | cohort rows, age columns, Cohort Rate values | Cohort heatmap; conditional color, totals off |
| Retention | Right bar | risk / Snapshot Customers | Inactivity |
| Revenue | Left bar | category / Merchandise Value | Product mix |
| Revenue | Right line | Date month / MoM Growth | Growth |
| Revenue | Bottom bar | product_id / Merchandise Value, Top N 10 | Product leaders |
| Operations | Top cards | On Time Rate, Delivery Days, Review Score, Cancellation Rate | Service |
| Operations | Left bar | fact_orders on_time / Review Score | Satisfaction association |
| Operations | Right bar | seller_id / Merchandise Value, Freight tooltip | Seller review |

Add a seller detail drill-through page with seller_id filter and item table, and back button. Add report tooltip page with Merchandise Value and Freight; assign to category and seller visuals. Add date and state slicers on order-based pages. Snapshot pages are fixed at dataset cutoff. Partial boundary months should be labeled. Power BI native PBIX is not included or tested. The guide is a starting layout, not a completed dashboard; Pareto visual and advanced dynamic tooltips require further authoring.
