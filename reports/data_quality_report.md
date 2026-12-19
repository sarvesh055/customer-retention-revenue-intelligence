# Data quality

| Table | Raw | Deduplicated | Exact duplicates | Missing cells |
|---|---:|---:|---:|---:|
| customers | 99441 | 99441 | 0 | 0 |
| orders | 99441 | 99441 | 0 | 4908 |
| order_items | 112650 | 112650 | 0 | 0 |
| order_payments | 103886 | 103886 | 0 | 0 |
| order_reviews | 99224 | 99224 | 0 | 145903 |
| products | 32951 | 32951 | 0 | 2448 |
| sellers | 3095 | 3095 | 0 | 0 |
| geolocation | 1000163 | 738332 | 261831 | 0 |
| translation | 71 | 71 | 0 | 0 |

Checks: {'foreign_keys': 'passed', 'item_payment_composite_keys': 'passed', 'nonnegative_values': 'passed', 'missing_payment_orders': 1, 'negative_delivery_durations': 0}

Missing values retained; negative delivery durations nulled; unknown category assigned; detailed per-column counts in JSON.