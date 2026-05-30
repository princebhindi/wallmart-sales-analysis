# Walmart Weekly Sales - Executive Analysis Report

## 📌 Executive Summary
This report summarizes the key analytical insights derived from the Exploratory Data Analysis (EDA) of the **Walmart Sales** dataset, covering 45 stores over a period of 143 weeks (from 2010 to 2012). 

---

## 📈 Key Metrics at a Glance
* **Total Weeks Evaluated:** 143 weeks
* **Average Weekly Sales per Store:** ~$1,046,965
* **Overall Average Temperature:** 60.6°F
* **Overall Average Unemployment Rate:** ~7.99%

---

## 💡 Top Actionable Insights

### 1. The Power of Holiday Seasons 🎄
* Holiday weeks (e.g., Thanksgiving, Christmas, Super Bowl, Labor Day) experience a significant sales boost.
* **Holiday Sales Lift:** Average sales during holiday weeks are **$1,122,887**, compared to **$1,041,256** during regular weeks.
* This represents an average increase of **8.1%** in weekly sales during holiday weeks.
* **Operational Recommendation:** Optimize inventory levels at least 2 weeks prior to Thanksgiving (late November) and Christmas (late December) to prevent out-of-stock situations for high-demand items.

### 2. Store Performance & Volatility Analysis 🏬
* **Top Performing Stores:** Store 20, Store 4, and Store 14 are the leading revenue drivers, averaging over **$2.0M** in weekly sales.
* **Underperforming Stores:** Store 33, Store 44, and Store 5 are the lowest performers, averaging under **$300K - $380K** in weekly sales.
* **Volatility (Standard Deviation):** Store 20 and Store 4 show highly volatile sales patterns (high standard deviation), meaning their sales are heavily dependent on promotional events and holiday shopping.
* **Operational Recommendation:** Store 33 and Store 5 have steady but low demand. Marketing campaigns or local inventory assortment changes should be targeted at these underperforming units to boost foot traffic.

### 3. Macroeconomic and Weather Factors 🌦️
* **Temperature:** Displays a mild negative correlation. Extremely hot weather (> 80°F) is associated with a minor dip in weekly sales. Moderate weather (40°F to 70°F) experiences the highest average weekly sales.
* **Fuel Prices:** Show **almost zero linear correlation** with weekly sales. Walmart’s consumers continue to purchase essential goods regardless of fluctuations in gas prices, showing high product demand inelasticity.
* **Unemployment & CPI:** Aggregate analysis shows a very weak direct correlation with sales. However, regional-level studies indicate that sudden inflation shifts (CPI changes) affect lower-income store regions more significantly.

---

## 📂 Project Directory Map
Here is how your data science workspace is structured:
* `data/Walmart_Sales.csv`: The cleaned raw sales dataset.
* `notebooks/walmart_sales_eda.ipynb`: Fully detailed, cell-by-cell Jupyter notebook containing interactive code, statistical analyses, and visualization plots.
* `sql/analytical_queries.sql`: Organized, production-ready MySQL analytical queries using table name `sales`.
* `reports/summary_report.md`: This executive report.
