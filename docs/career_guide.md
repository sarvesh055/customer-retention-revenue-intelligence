# Career guide
## Resume title
Customer Retention & Revenue Intelligence | Python, MySQL, Power BI (report specification)

- Developed and executed a Python ETL pipeline across nine relational e-commerce datasets, validating keys and reconciling payments across 99,441 orders.
- Analyzed R$15.42M in delivered-order transaction value using customer segmentation, cohort retention and delivery performance analysis; identified a 3.00% observed repeat purchase rate.
- Authored 28 MySQL business queries and a five-page Power BI report specification with DAX measures; local database and dashboard implementation pending.

Repository description: Reproducible Olist e-commerce analytics with Python ETL, SQL business analysis, RFM, cohorts and BI report specifications.

LinkedIn draft: I built a customer retention and revenue intelligence project using Olist's historical marketplace data. The Python analysis reconciled 99,441 orders and identified R$15.42M in delivered transaction value, a 3% repeat purchase rate, and a strong association between delivery delays and lower review scores. The repository includes MySQL queries, customer segmentation, cohort analysis and a Power BI implementation guide. Next step: validate the SQL and complete the report in Power BI Desktop.

Keywords: Python, Pandas, SQL, MySQL, ETL, data quality, data modeling, DAX, Power BI, RFM, cohort retention, customer analytics, KPI reporting, revenue intelligence.

## Interview introduction (30 seconds)
I built an e-commerce analytics pipeline on Olist's nine relational datasets. I cleaned and reconciled the data, calculated transaction KPIs, and used RFM and cohorts to understand retention. The analysis showed only 3% of delivered-order customers returned within the observed history and late orders had substantially lower review scores. I also prepared MySQL queries and a Power BI report specification.

## 60 seconds
The key challenge was joining tables without multiplying payments by item counts. I aggregated payments and reviews to order grain, validated relational keys, and maintained a separate item fact for categories and sellers. I then used stable customer identifiers for retention and value analysis. The project measures R$15.42M in delivered transaction value, not Olist's actual revenue. My recommendation is to test second-purchase campaigns and monitor seller delivery performance. The Python outputs were reconciled; the SQL and Power BI require local execution.

## Technical walkthrough
Extract original CSVs, remove exact duplicates, convert timestamps, verify keys, aggregate payments/reviews, export separate facts and dimensions, compute delivered-order metrics, segment customers, generate cohort matrix, export BI tables. Pandas handles relational transformations; NumPy supports vectorized rules; MySQL demonstrates relational analytics; Power BI is the reporting layer; DAX handles filter-context calculations.

## Interview questions

**1. What problem does the project solve?**

Understand repeat purchasing, transaction value and delivery performance.


**2. What is Olist?**

A Brazilian marketplace represented by historical public relational data.


**3. How many orders?**

99,441 across all statuses.


**4. Why nine tables?**

They describe separate business entities and events.


**5. What is ETL?**

Extract, transform, load.


**6. Why Pandas?**

Efficient CSV loading, joins and aggregation.


**7. Why NumPy?**

Vectorized conditional features and numerical checks.


**8. Why MySQL?**

Relational modeling and analytical SQL.


**9. Why Power BI?**

Interactive business reporting; the report is specified, not yet built.


**10. What is grain?**

What one row represents.


**11. Order fact grain?**

One row per order.


**12. Item fact grain?**

One row per order and item number.


**13. Why aggregate payments first?**

Prevent one-to-many joins inflating transaction value.


**14. Why aggregate reviews?**

Avoid multiplying orders; each order gets a mean score.


**15. Why unique customer ID?**

Order-specific customer IDs do not identify repeat buyers.


**16. What is a primary key?**

A unique non-null row identifier.


**17. What is a foreign key?**

A reference to a parent key.


**18. How were nulls handled?**

Retained unknowns, assigned unknown category, excluded invalid negative durations.


**19. How were duplicates treated?**

Removed exact duplicate rows and checked key uniqueness.


**20. What is transaction value?**

Sum of delivered-order payments, including freight.


**21. Is it company revenue?**

No, commission and cost data are unavailable.


**22. What is AOV?**

Mean known payment total per delivered order.


**23. What is repeat rate?**

Share of delivered customers with more than one delivered order.


**24. What was repeat rate?**

3.00%.


**25. What is RFM?**

Recency, frequency, monetary value.


**26. Why not frequency quintiles?**

Most customers have exactly one order, so ties dominate.


**27. What is cohort analysis?**

Group by first purchase month and measure returns over time.


**28. Why blank cohort cells?**

Those months have not been fully observed.


**29. What is month-one retention?**

Returning customers in month one divided by original cohort size.


**30. What is CLV?**

Expected lifetime value; this project reports historical value, not a future estimate.


**31. Why no churn model?**

Non-contractual buying and sparse repeat history limit validated labels.


**32. What is inactivity threshold?**

252 days, based on the 90th percentile of positive repeat intervals.


**33. Is inactive confirmed churn?**

No; customers may return.


**34. What is data leakage?**

Using information unavailable at prediction time.


**35. How was on-time defined?**

Actual delivery calendar date at or before estimated date.


**36. How do ratings differ?**

4.29 on time versus 2.27 late.


**37. Does lateness cause lower ratings?**

The data demonstrates association, not causation.


**38. What is a window function?**

A calculation across related rows without collapsing the result.


**39. What does LAG do?**

Returns a prior row value within an ordered window.


**40. What is a CTE?**

A named temporary query expression.


**41. What is DAX?**

A language for measures and calculated expressions in Power BI.


**42. What is filter context?**

Filters affecting measure evaluation.


**43. How did you test outputs?**

Reconciled order/payment totals, customer totals and cohort bounds.


**44. What remains unverified?**

MySQL execution, Power BI report and DAX runtime.


**45. What would you improve?**

Out-of-time risk validation, staged database loads and controlled retention experiments.


**46. How would you measure campaign impact?**

Randomized holdout and incremental repeat rate/value net of costs.
