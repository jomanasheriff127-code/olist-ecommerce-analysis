# Olist E-Commerce Business Analysis

An end-to-end SQL and Python data analysis project exploring sales performance, customer behaviour, product categories, geographic markets, payment methods and operational efficiency using the Brazilian Olist e-commerce dataset.

Developed as Task 1 of the UneeQ Interns Data Analysis Internship — Batch 36.

## Executive Overview

![Executive Overview](visuals/10_executive_overview.png)

## Project Objectives

- Build a relational MySQL database from multiple raw CSV files.
- Validate data completeness, consistency and referential integrity.
- Analyse historical sales performance and growth trends.
- Identify leading product categories and geographic markets.
- Evaluate customer spending and repeat purchase behaviour.
- Analyse seller performance and payment preferences.
- Investigate delivery performance and customer satisfaction.
- Translate analytical findings into actionable business recommendations.

## Dataset

The project uses the Brazilian E-Commerce Public Dataset by Olist, covering historical transactions from 2016 to 2018.

[Original Dataset on Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

| Dataset | Records |
|---|---:|
| Customers | 99,441 |
| Orders | 99,441 |
| Order Items | 112,650 |
| Payments | 103,886 |
| Reviews | 99,224 |
| Products | 32,951 |
| Sellers | 3,095 |
| Geolocation | 1,000,163 |
| Category Translation | 71 |
| **Total** | **1,550,922** |

The database consists of nine tables and six validated foreign key relationships.

## Technologies Used

- MySQL 8.0
- SQL
- Python
- Pandas
- Matplotlib
- ReportLab
- Visual Studio Code
- Git and GitHub

## Technical Skills Demonstrated

### SQL

- Relational database design
- Primary and foreign key constraints
- Composite primary keys
- Data import and transformation
- Data quality validation
- INNER JOIN and LEFT JOIN
- Aggregate functions
- Conditional expressions
- Subqueries
- Common Table Expressions (CTEs)
- Window functions
- LAG()
- DENSE_RANK()
- NTILE()
- Cumulative aggregations
- Financial reconciliation

### Python

- CSV and TSV data preparation
- Automated SQL result conversion and export
- Data manipulation using Pandas
- Data visualisation using Matplotlib
- Automated PDF report generation using ReportLab

## Data Quality and Validation

Data quality checks were performed before business analysis to ensure reliable results.

Key validation activities included:

- Verifying imported record counts against source files.
- Checking primary key uniqueness.
- Validating six foreign key relationships.
- Identifying missing product attributes.
- Investigating repeated review identifiers.
- Identifying inconsistent transaction dates.
- Checking invalid review scores and payment values.
- Investigating missing payment records.
- Preventing duplicate aggregation caused by one-to-many relationships.

All nine tables were successfully imported with zero warnings in their final imports.

Missing values and source anomalies were documented and preserved where appropriate rather than removed unnecessarily.

## Key Performance Indicators

| KPI | Result |
|---|---:|
| Merchandise Sales | R$13,221,498.11 |
| Total Orders | 99,441 |
| Delivered Orders | 96,478 |
| Units Sold | 110,197 |
| Purchasing Customers | 93,358 |
| Average Order Value | R$137.04 |
| Year-over-Year Sales Growth | 141.13% |
| Delivery Completion Rate | 97.02% |
| On-Time Delivery Rate | 93.23% |
| Average Delivery Duration | 12.54 days |
| Average Review Score | 4.09/5 |
| Repeat Purchase Rate | 3.00% |
| Active Sellers | 2,970 |
| Payment Reconciliation Match Rate | 99.69% |

Sales and purchasing metrics are based on delivered orders. Merchandise sales exclude freight charges and do not represent Olist's actual revenue or profit.

Year-over-year growth compares January-August 2017 with January-August 2018.

## Business Analysis

### 1. Sales Performance

![Monthly Sales](visuals/01_monthly_sales.png)

- Total merchandise sales reached R$13.22 million.
- November 2017 was the highest-performing month, generating approximately R$987,765.
- Monthly sales remained above R$800,000 throughout January-August 2018.

### 2. Year-over-Year Growth

![Year-over-Year Growth](visuals/02_yoy_sales.png)

- Comparable sales increased from R$2.99 million in 2017 to R$7.22 million in 2018.
- Sales grew by 141.13%.
- Delivered orders increased by 139.94%.
- Growth was primarily driven by transaction volume rather than higher average order values.

### 3. Product Category Performance

![Top Product Categories](visuals/03_top_categories.png)

- Health and Beauty was the leading category by sales, generating R$1.23 million.
- Watches and Gifts ranked second by merchandise sales.
- Bed, Bath and Table achieved the highest sales volume.
- The five leading categories contributed approximately 39.83% of total sales.

### 4. Geographic Sales Performance

![Geographic Sales](visuals/04_geographic_sales.png)

- Sao Paulo contributed 38.33% of total merchandise sales.
- Sao Paulo, Rio de Janeiro and Minas Gerais collectively contributed approximately 63.38%.
- Geographic differences in freight charges highlight opportunities for further logistics investigation.

### 5. Customer Spending Segmentation

![Customer Segmentation](visuals/05_customer_segmentation.png)

Customers were divided into four spending quartiles using the NTILE() window function.

| Customer Segment | Sales Contribution | Repeat Purchase Rate |
|---|---:|---:|
| High Value | 62.53% | 7.19% |
| Medium-High Value | 20.78% | 2.84% |
| Medium-Low Value | 11.55% | 1.53% |
| Low Value | 5.14% | 0.43% |

The highest-spending 50% of customers contributed 83.31% of total merchandise sales.

### 6. Customer Repeat Purchase Behaviour

![Customer Retention](visuals/06_customer_retention.png)

- 90,557 customers placed one delivered order.
- 2,801 customers placed multiple delivered orders.
- The observed repeat purchase rate was 3.00%.

These results describe purchasing behaviour within the observed period and do not establish permanent customer churn.

### 7. Seller Performance

- 3,095 registered sellers were identified.
- 2,970 sellers recorded at least one delivered order.
- Sellers located in Sao Paulo generated approximately 64.36% of total merchandise sales.
- Regional seller concentration presents an opportunity to investigate geographic expansion.

### 8. Payment Method Analysis

![Payment Methods](visuals/07_payment_methods.png)

Credit cards represented the largest share of recorded payment value.

| Payment Method | Share of Payment Value |
|---|---:|
| Credit Card | 78.46% |
| Boleto | 17.96% |
| Voucher | 2.22% |
| Debit Card | 1.35% |

Approximately 66.8% of credit card payment records with valid positive installment counts involved multiple installments.

### 9. Payment Reconciliation

Order-level merchandise and freight values were reconciled against recorded payments using separately aggregated datasets.

| Reconciliation Status | Orders |
|---|---:|
| Matched | 96,178 |
| Above Expected | 260 |
| Below Expected | 39 |
| Missing Payment | 1 |
| **Total** | **96,478** |

- Reconciliation tolerance: R$0.01.
- Match rate: 99.69%.
- Net payment difference: R$2,688.02.

The identified differences require further investigation and do not establish fraudulent activity.

### 10. Delivery Performance

![Delivery Performance](visuals/08_delivery_performance.png)

- 96,470 delivered orders were evaluated.
- 89,936 orders arrived on time.
- 6,534 orders arrived late.
- Average delivery duration was 12.54 days.
- Average delay among late orders was 10.62 days.

### 11. Customer Satisfaction

![Delivery and Satisfaction](visuals/09_delivery_satisfaction.png)

| Metric | On-Time Orders | Late Orders |
|---|---:|---:|
| Average Review Score | 4.29/5 | 2.27/5 |
| Positive Review Rate | 82.64% | 26.74% |

For this comparison, reviews were aggregated at order level, with an average score of at least 4 classified as positive.

Late deliveries were associated with substantially lower customer satisfaction. The findings demonstrate an association rather than a proven causal relationship.

## Business Recommendations

1. Strengthen customer retention through loyalty initiatives and post-purchase engagement.
2. Develop targeted engagement strategies for high-spending customers.
3. Investigate delivery delays in regions with high delay rates and volumes.
4. Evaluate opportunities for regional seller expansion.
5. Monitor product categories using both sales value and sales volume.
6. Maintain reliable and flexible payment options.
7. Implement periodic order-level payment reconciliation.
8. Establish recurring business performance monitoring.

## Project Structure

```text
olist-ecommerce-analysis/
│
├── sql/
│   ├── 01_create_tables.sql
│   ├── 02_import_data.sql
│   ├── 03_data_quality.sql
│   ├── 03b_add_constraints.sql
│   ├── 04_business_analysis.sql
│   └── 05_advanced_analysis.sql
│
├── scripts/
│   ├── prepare_data.py
│   ├── export_results.py
│   ├── create_visuals.py
│   └── create_report.py
│
├── results/
│   ├── data_quality.txt
│   ├── business_analysis.txt
│   ├── advanced_analysis.txt
│   └── csv/
│       ├── business_analysis_01.csv
│       ├── ...
│       └── advanced_analysis_06.csv
│
├── visuals/
│   ├── 01_monthly_sales.png
│   ├── 02_yoy_sales.png
│   ├── 03_top_categories.png
│   ├── 04_geographic_sales.png
│   ├── 05_customer_segmentation.png
│   ├── 06_customer_retention.png
│   ├── 07_payment_methods.png
│   ├── 08_delivery_performance.png
│   ├── 09_delivery_satisfaction.png
│   └── 10_executive_overview.png
│
├── documentation/
│   └── Olist_Business_Analysis_Report.pdf
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Reproduction

### Prerequisites

- MySQL 8.0
- Python 3.9 or a compatible newer version
- Git

The project was developed using MySQL 8.0.34 and Python 3.9.6.

### 1. Download the Dataset

Download the nine original CSV files from the Kaggle dataset and place them inside a local `data/` directory in the project root.

The raw dataset is not included in this repository.

### 2. Create a Python Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Prepare the Data

```bash
python scripts/prepare_data.py
```

This script converts the reviews and geolocation CSV files into MySQL-compatible TSV files.

### 5. Set Up the MySQL Database

Run MySQL from the project root with local file imports enabled.

```bash
mysql --local-infile=1 -u root -p
```

If MySQL is not available in the system PATH on macOS, use:

```bash
/usr/local/mysql/bin/mysql --local-infile=1 -u root -p
```

Create the database:

```sql
CREATE DATABASE IF NOT EXISTS uneeq_ecommerce;
USE uneeq_ecommerce;
```

Execute the SQL scripts in the following order on a fresh database:

```sql
SOURCE sql/01_create_tables.sql;

SET GLOBAL local_infile = ON;

SOURCE sql/02_import_data.sql;

SET GLOBAL local_infile = OFF;

SOURCE sql/03_data_quality.sql;
SOURCE sql/03b_add_constraints.sql;
```

Administrative permissions may be required to enable local file imports.

The import and constraint scripts are intended for initial database setup and should not be repeatedly executed against populated tables.

### 6. Export SQL Results

Exit MySQL:

```sql
EXIT;
```

From the project root, create the results directory if necessary:

```bash
mkdir -p results/csv
```

Execute the analytical SQL scripts and save their formatted outputs:

```bash
mysql -u root -p --table uneeq_ecommerce < sql/04_business_analysis.sql > results/business_analysis.txt

mysql -u root -p --table uneeq_ecommerce < sql/05_advanced_analysis.sql > results/advanced_analysis.txt
```

To export the data quality results:

```bash
mysql -u root -p --table uneeq_ecommerce < sql/03_data_quality.sql > results/data_quality.txt
```

If MySQL is not available in the system PATH, use `/usr/local/mysql/bin/mysql` instead of `mysql`.

Convert the saved business and advanced analysis results into individual CSV files:

```bash
python scripts/export_results.py
```

The script generates 34 analytical CSV files inside `results/csv/`.

### 7. Generate Visualisations

```bash
python scripts/create_visuals.py
```

The script generates ten business visualisations inside the `visuals/` directory.

### 8. Generate the Business Report

```bash
python scripts/create_report.py
```

The generated report will be saved inside the `documentation/` directory.

## Project Deliverables

| Deliverable | Quantity |
|---|---:|
| Relational Database Tables | 9 |
| Imported Records | 1,550,922 |
| Foreign Key Constraints | 6 |
| SQL Scripts | 6 |
| Business Analysis Queries | 28 |
| Advanced Analysis Queries | 6 |
| SQL Text Result Files | 3 |
| Exported Analytical CSV Files | 34 |
| Python Scripts | 4 |
| Business Visualisations | 10 |
| Business Analysis Report | 20 pages |

## Full Business Analysis Report

The complete report includes the executive summary, methodology, data quality assessment, analytical findings, business recommendations and project limitations.

[View the Full Business Analysis Report](documentation/Olist_Business_Analysis_Report.pdf)

## Limitations

- The dataset represents historical transactions from 2016 to 2018.
- Merchandise sales do not represent platform revenue or profitability.
- Recorded freight charges do not necessarily represent actual logistics costs.
- Missing product attributes and transaction information limit certain analyses.
- Customer repeat purchase behaviour is limited to the observed period.
- Historical customer spending segments do not predict future customer lifetime value.
- Observed relationships do not establish causality.
- The report narrative reflects the verified historical dataset and would require updating if the underlying data changed.

## Dataset Attribution

Dataset: Brazilian E-Commerce Public Dataset by Olist.

Source: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

Dataset licence: Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0).

Licence details: https://creativecommons.org/licenses/by-nc-sa/4.0/

The original dataset belongs to its respective owners. This project was developed for educational and non-commercial analytical purposes.

The dataset was transformed through data preparation, relational database implementation, SQL aggregation and analytical visualisation. Dataset-derived material remains subject to the applicable source licence.

## Author

**Jomana Sherif**

Business Informatics Student — German International University (GIU)

UneeQ Interns — Data Analysis Internship

Batch 36 | December 2026