# Retail Sales Data Pipeline

This project is a simple end-to-end data pipeline built using a retail sales dataset. The goal was to take raw transaction data, clean it, and create a few aggregated outputs that can be used for basic analysis.

The pipeline is split into three stages: Bronze, Silver, and Gold.

---

## What the project does

The raw dataset is first loaded into the Bronze layer without any changes.

In the Silver layer, the data is cleaned and prepared. This includes:
- Fixing date formats
- Checking for missing values
- Removing invalid records
- Adding useful columns like Month, Year, and Age Group
- Creating a validity flag for filtering bad data

The Gold layer is where the actual analysis happens. Here the cleaned data is grouped into summary tables to make it easier to understand business performance.

---

## Gold outputs

The final outputs include:

- Daily sales summary (revenue, orders, quantity)
- Product performance (which products sell the most)
- Customer summary (who spends the most)

These tables are meant to support basic business reporting.

---

## Tools used

- Python
- Pandas
- VS Code
- CSV files for storage

---

## Project structure
