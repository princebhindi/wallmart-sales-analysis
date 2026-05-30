# Walmart Weekly Sales Analysis & Insights

This repository contains a structured data analysis and reporting workspace for the **Walmart Weekly Sales** dataset. The objective is to perform comprehensive Exploratory Data Analysis (EDA) in Jupyter Notebook style, generate rich data visualizations, and provide optimized MySQL analytical queries to extract strategic business insights.

---

## 📂 Project Organization & Directory Structure

```text
WallmartSales/
├── data/
│   └── Walmart_Sales.csv          # Cleaned Walmart sales dataset
├── notebooks/
│   └── walmart_sales_eda.ipynb    # Cell-by-cell Jupyter Notebook (Full EDA)
├── sql/
│   └── analytical_queries.sql     # Standard MySQL queries (Table: sales)
├── reports/
│   ├── summary_report.md          # Executive analysis summary report
│   ├── 1_sales_trend_over_time.png# Visual: Total sales trends over time
│   ├── 2_store_sales_comparison.png# Visual: Store-wise revenue ranking
│   ├── 3_holiday_impact_comparison.png# Visual: Sales distribution on holidays
│   ├── 4_correlation_heatmap.png  # Visual: Matrix of macroeconomic factors
│   └── 5_macroeconomic_scatterplots.png# Visual: Regression charts (CPI, Unemployment, Temp)
└── scripts/
    ├── generate_plots.py          # Python automation script for plotting
    └── build_notebook.py          # Script that generated the Jupyter notebook
```

---

## 🛠️ Setup & Execution Guide

### 1. Data Science & Visualizations (Python)
Ensure you have the required analytical libraries installed. Run the following in your terminal:
```bash
pip install pandas matplotlib seaborn
```

* **To generate all visualization images:**
  Simply execute the automated script:
  ```bash
  py scripts/generate_plots.py
  ```
  This will dynamically scan your dataset, perform processing, and export high-resolution PNG charts directly into the `reports/` folder.

* **To run the Interactive Notebook:**
  Open `notebooks/walmart_sales_eda.ipynb` in VS Code or Jupyter Notebooks and run all cells.

---

### 2. Database Analytics (MySQL)
All queries in `sql/analytical_queries.sql` are written strictly in **MySQL dialect** and reference a target table named **`sales`**. 
* To run, simply import `data/Walmart_Sales.csv` into a MySQL table named `sales`.
* Open `sql/analytical_queries.sql` and run queries in your favorite SQL client (MySQL Workbench, DBeaver, etc.) to get instant metrics on store performance, volatility, seasonality, and lift.

---

## 💡 Executive Insights Summary

### 1. Holiday Sales Boost 🎄
Average sales during holiday weeks are **$1,122,887**, compared to **$1,041,256** on regular weeks. This is a **8.1% lift** in average weekly revenue. Retail inventory adjustments should be locked in 2-3 weeks before key holiday periods.

### 2. Store Sales Variance 🏬
* **Top Stores:** Store 20, Store 4, and Store 14 are major revenue powerhouses averaging over **$2.0M** per week.
* **Underperforming Stores:** Store 33, Store 44, and Store 5 are lowest in sales, averaging under **$380K** per week.
* **Volatility:** Store 20 and Store 4 experience high volatility (standard deviation), indicating high seasonal sensitivity.

### 3. Macroeconomic Factors 🌦️
* **Temperature:** Shows a slight negative correlation. Hotter weather is associated with lower store visits.
* **Fuel Prices:** Has practically **zero linear correlation** with sales. Demand is highly inelastic to gas price fluctuations.
* **Unemployment & CPI:** Show minor, store-specific correlation variances but minimal aggregate impact.
