
# Customer Retention & Revenue Intelligence System

An end-to-end e-commerce analytics project using Python, MySQL and Power BI to uncover customer purchasing patterns, retention opportunities, transaction trends and operational performance.

## Project Overview

This project analyzes the Brazilian Olist E-Commerce dataset to transform raw transactional data into actionable business insights through an integrated data analytics pipeline and interactive business intelligence reports.

## Technology Stack

- Python – Pandas, NumPy, Matplotlib, Seaborn
- SQL – MySQL 8, CTEs, Window Functions, Joins
- Power BI – DAX, Data Modeling, Interactive Reports
- SQLAlchemy – Database Integration
- Jupyter Notebook – Exploratory Analysis
- Pytest – Automated Data Validation

## Dataset

- 9 relational datasets
- 1.54 million source records
- 99,441 orders
- 96,096 unique customers
- Historical data from 2016–2018

Source: [Olist Brazilian E-Commerce Dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

## Project Architecture


```mermaid
graph TD
    A["Raw CSV Data"] --> B["Python ETL"]
    B --> C["Data Validation"]
    C --> D["Processed Data"]
    D --> E["MySQL Database"]
    D --> F["Customer Analytics"]
    E --> G["Business SQL Analysis"]
    D --> H["Power BI Reports"]
    F --> H
    H --> I["Business Insights"]
```


## Key Features

- Automated ETL and data quality validation
- Relational database integration with 12 tables
- 28 business-oriented SQL queries
- RFM-based customer segmentation
- Customer cohort retention analysis
- Historical customer value analysis
- Customer inactivity risk profiling
- Product and seller performance analysis
- Delivery performance and customer satisfaction analysis
- Five Power BI report pages

## Key Business Findings

| Metric | Result |
|---|---:|
| Total Orders | 99,441 |
| Unique Customers | 96,096 |
| Delivered Orders | 96,478 |
| Delivered Transaction Value | R$15.42M |
| Average Order Value | R$159.86 |
| Repeat Purchase Rate | 3.00% |
| Average Customer Value | R$165.20 |
| On-Time Delivery Rate | 93.23% |
| Average Delivery Duration | 12.56 days |
| Average Review Score | 4.16/5 |
| Cancellation Rate | 0.63% |

## Power BI Dashboards

### 1. Executive Overview

Business KPIs, monthly transaction trends, geographical performance and order status distribution.

![Executive Overview](dashboards/screenshots/executive_overview.png)

### 2. Customer Intelligence

RFM segmentation, customer value contribution and repeat purchasing behaviour.

![Customer Intelligence](dashboards/screenshots/customer_intelligence.png)

### 3. Retention & Churn

Cohort retention heatmap and purchasing inactivity risk classification.

![Retention and Churn](dashboards/screenshots/retention_churn.png)

### 4. Revenue Intelligence

Merchandise value, freight charges, product category performance and seller rankings.

![Revenue Intelligence](dashboards/screenshots/revenue_intelligence.png)

### 5. Operational Intelligence

Delivery performance, customer satisfaction and regional delivery duration.

![Operational Intelligence](dashboards/screenshots/operational_intelligence.png)

## Business Recommendations

- Pilot targeted campaigns to encourage second purchases.
- Prioritize retention initiatives for high-value customer segments.
- Monitor seller delivery performance and investigate regional delays.
- Improve delivery reliability to support customer satisfaction.
- Evaluate product category performance for assortment opportunities.

## Project Structure

```text
customer-retention-revenue-intelligence/
├── dashboards/
├── data/
├── docs/
├── notebooks/
├── reports/
├── sql/
├── src/
├── tests/
├── visualizations/
├── requirements.txt
├── PROJECT_STATUS.md
└── README.md
```

## Installation and Execution

Create a Python virtual environment and install dependencies.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Download the original dataset and extract all nine CSV files into `data/raw/`.

Execute the pipeline:

```bash
python src/pipeline.py
python src/analytics.py
python -m pytest tests -q
```

For MySQL integration:

1. Execute `sql/01_database_setup.sql`.
2. Copy `.env.example` to `.env` and configure database credentials.
3. Execute `python src/load.py`.
4. Execute `sql/05_analytical_views.sql`.
5. Execute the validation and business analysis SQL scripts.

## Limitations

- Transaction value represents observed marketplace payments, not company revenue or profit.
- Customer inactivity classifications are descriptive, not validated churn predictions.
- Customer value represents historical spending rather than predicted lifetime value.
- Raw datasets, database credentials and the data-containing Power BI file are excluded from the public repository.
- Dashboard screenshots and implementation instructions are provided.

## Author

Sarvesh Chavan

B.E. Artificial Intelligence & Data Science | 2027

[GitHub Profile](https://github.com/sarvesh055)
