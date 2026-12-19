# Architecture
```mermaid
flowchart LR
 A[Original CSVs] --> B[Python ETL] --> C[Validation] --> D[Processed facts and dimensions] --> E[MySQL]
 D --> F[Python analytics] --> G[Power BI CSV model]
 E --> H[Business SQL]
 G --> I[Business recommendations]
```
```mermaid
erDiagram
 DIM_CUSTOMERS ||--o{ FACT_ORDERS : places
 FACT_ORDERS ||--o{ FACT_ITEMS : contains
 FACT_ORDERS ||--o{ PAYMENTS : receives
 DIM_PRODUCTS ||--o{ FACT_ITEMS : describes
 DIM_SELLERS ||--o{ FACT_ITEMS : fulfills
```
Order grain: one order. Item grain: order plus item number. Payments: order plus payment sequence. Customer analytics: unique customer. Geo: median coordinates per ZIP. Cohort: first month plus age. Review scores averaged per order before joining.
