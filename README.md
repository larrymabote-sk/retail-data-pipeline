# RetailFlow — Retail Sales Data Pipeline

An end-to-end batch data pipeline built in Python that transforms raw retail transaction data into analytics-ready insights using the Medallion Architecture (Bronze → Silver → Gold).

---

## Project Overview

This project simulates a real-world data engineering pipeline where raw sales data from a retail system is ingested, cleaned, validated and aggregated into structured analytical outputs.

The pipeline follows industry-standard Medallion Architecture — preserving raw data integrity while producing clean, reliable data for business analysis.

---

## Architecture
```
Raw CSV (Source)
      ↓
Bronze Layer — Raw data stored exactly as received, no changes
      ↓
Silver Layer — Cleaned, validated and enriched data
      ↓
Gold Layer — Aggregated, analytics-ready business metrics
      ↓
Summary Report — Business insights in plain English
```

---

## What Each Layer Does

### Bronze
- Ingests raw retail sales CSV
- Stores data exactly as received — no modifications
- Acts as a permanent safety net for raw data recovery

### Silver
- Fixes data types (dates, integers, categories)
- Validates business rules:
  - Quantity must be positive
  - Price must be positive
  - Total Amount must match Quantity x Price per Unit
- Flags invalid records with is_valid and invalid_reason columns instead of deleting them
- Derives new analytical columns:
  - Month, Month Name, Quarter, Year, Day of Week
  - Age Group (binned from raw age)

### Gold
- Filters to valid records only
- Produces six analytical output files:
  - sales_summary.csv — daily revenue, orders and quantity
  - product_summary.csv — revenue and quantity by category
  - customer_summary.csv — spend and order count per customer
  - revenue_by_gender.csv — revenue split by gender
  - revenue_by_age.csv — revenue split by age group
  - revenue_by_age_and_category.csv — combined age and category analysis

---

## Key Design Decisions

**Why Medallion Architecture?**
Cleaning data before storing it risks permanently losing information that could be valuable for deeper analysis. By storing raw data first in Bronze, nothing is ever lost. Silver applies cleaning rules and Gold aggregates for analytics.

**Why flag invalid records instead of deleting them?**
Deleted data cannot be investigated. Flagging preserves the original record while excluding it from analysis — allowing data quality issues to be traced back to their source.

**Why derive columns in Silver instead of Gold?**
Columns like Month and Age Group are used across multiple Gold analyses. Deriving them once in Silver avoids repeating the same calculation and keeps Gold layer code clean.

---

## Business Insights Produced

- Total revenue, orders and quantity for the full year
- Top performing product category by revenue
- Revenue contribution percentage per product category
- Revenue breakdown by gender
- Revenue breakdown by age group (highest to lowest)
- Combined age group and product category analysis

---

## Tools Used

- Python 3
- Pandas
- VS Code
- CSV files

---

## How to Run

1. Clone the repository:
git clone https://github.com/yourusername/retailflow.git
cd retailflow

2. Create and activate virtual environment:
python -m venv venv
.\venv\Scripts\Activate.ps1

3. Install dependencies:
pip install -r requirements.txt

4. Run the pipeline in order:
python bronze_layer.py
python silver_layer.py
python gold_layer.py
python summary_report.py

---

## Folder Structure

retailflow/
    archive/
        retail_sales_dataset.csv
    bronze/
        raw_sales_data.csv
    silver/
        cleaned_sales_data.csv
    gold/
        sales_summary.csv
        product_summary.csv
        customer_summary.csv
        revenue_by_gender.csv
        revenue_by_age.csv
        revenue_by_age_and_category.csv
    bronze_layer.py
    silver_layer.py
    gold_layer.py
    summary_report.py
    requirements.txt
    .gitignore
    README.md

---

## Author

Larry — Data Engineering Portfolio Project