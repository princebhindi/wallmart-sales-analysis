-- =========================================================================
-- Walmart Sales - MySQL Analytical Queries
-- Table Name: sales
-- Target Database: MySQL
-- =========================================================================

-- 1. Total and Average Sales Across the Entire Dataset
SELECT 
    COUNT(*) AS total_weeks,
    SUM(Weekly_Sales) AS grand_total_sales,
    AVG(Weekly_Sales) AS overall_avg_weekly_sales
FROM sales;


-- 2. Top 5 Performing Stores (Highest Total Sales)
SELECT 
    Store,
    SUM(Weekly_Sales) AS total_sales,
    AVG(Weekly_Sales) AS avg_weekly_sales,
    MIN(Weekly_Sales) AS min_weekly_sales,
    MAX(Weekly_Sales) AS max_weekly_sales
FROM sales
GROUP BY Store
ORDER BY total_sales DESC
LIMIT 5;


-- 3. Bottom 5 Performing Stores (Lowest Total Sales)
SELECT 
    Store,
    SUM(Weekly_Sales) AS total_sales,
    AVG(Weekly_Sales) AS avg_weekly_sales
FROM sales
GROUP BY Store
ORDER BY total_sales ASC
LIMIT 5;


-- 4. Store-wise Sales Volatility (Standard Deviation & Coefficient of Variation)
-- Analyzes which stores are steady vs. highly volatile in their sales
SELECT 
    Store,
    AVG(Weekly_Sales) AS avg_sales,
    STDDEV(Weekly_Sales) AS sales_std_dev,
    ROUND((STDDEV(Weekly_Sales) / AVG(Weekly_Sales)) * 100, 2) AS coefficient_of_variation_pct
FROM sales
GROUP BY Store
ORDER BY sales_std_dev DESC;


-- 5. Impact of Holidays on Weekly Sales
-- Compare average sales during Holiday weeks vs. Regular weeks
SELECT 
    CASE WHEN Holiday_Flag = 1 THEN 'Holiday Week' ELSE 'Regular Week' END AS week_type,
    COUNT(*) AS number_of_weeks,
    SUM(Weekly_Sales) AS total_sales,
    AVG(Weekly_Sales) AS avg_weekly_sales
FROM sales
GROUP BY Holiday_Flag;


-- 6. Store-wise Holiday Sales Increase (Sales Lift Ranking)
-- Shows which store benefits the most during holiday seasons
WITH RegularSales AS (
    SELECT Store, AVG(Weekly_Sales) AS avg_regular_sales
    FROM sales
    WHERE Holiday_Flag = 0
    GROUP BY Store
),
HolidaySales AS (
    SELECT Store, AVG(Weekly_Sales) AS avg_holiday_sales
    FROM sales
    WHERE Holiday_Flag = 1
    GROUP BY Store
)
SELECT 
    r.Store,
    ROUND(r.avg_regular_sales, 2) AS avg_regular_sales,
    ROUND(h.avg_holiday_sales, 2) AS avg_holiday_sales,
    ROUND((h.avg_holiday_sales - r.avg_regular_sales), 2) AS holiday_sales_lift,
    ROUND(((h.avg_holiday_sales - r.avg_regular_sales) / r.avg_regular_sales) * 100, 2) AS lift_percentage
FROM RegularSales r
JOIN HolidaySales h ON r.Store = h.Store
ORDER BY lift_percentage DESC;


-- 7. Monthly Sales Trend Analysis
-- Groups sales by Year and Month to track seasonality.
-- Uses STR_TO_DATE to safely parse the 'DD-MM-YYYY' date format in MySQL.
SELECT 
    YEAR(STR_TO_DATE(Date, '%d-%m-%Y')) AS sales_year, 
    MONTH(STR_TO_DATE(Date, '%d-%m-%Y')) AS sales_month, 
    SUM(Weekly_Sales) AS total_sales,
    AVG(Weekly_Sales) AS avg_weekly_sales
FROM sales
GROUP BY sales_year, sales_month
ORDER BY sales_year, sales_month;


-- 8. Impact of Unemployment on Sales
-- Categorizes unemployment rates into brackets to see sales impact
SELECT 
    CASE 
        WHEN Unemployment < 5.0 THEN 'Low (< 5.0%)'
        WHEN Unemployment BETWEEN 5.0 AND 7.5 THEN 'Medium (5.0% - 7.5%)'
        WHEN Unemployment BETWEEN 7.5 AND 10.0 THEN 'High (7.5% - 10.0%)'
        ELSE 'Very High (> 10.0%)'
    END AS unemployment_bracket,
    COUNT(*) AS sample_weeks,
    ROUND(AVG(Weekly_Sales), 2) AS avg_weekly_sales,
    ROUND(AVG(CPI), 2) AS avg_cpi
FROM sales
GROUP BY unemployment_bracket
ORDER BY avg_weekly_sales DESC;


-- 9. Temperature Range Impact on Sales
-- Checks if sales are higher in moderate, hot, or cold weather
SELECT 
    CASE 
        WHEN Temperature < 40 THEN 'Cold (< 40°F)'
        WHEN Temperature BETWEEN 40 AND 70 THEN 'Moderate (40°F - 70°F)'
        ELSE 'Hot (> 70°F)'
    END AS temp_range,
    COUNT(*) AS count_weeks,
    ROUND(AVG(Weekly_Sales), 2) AS avg_weekly_sales
FROM sales
GROUP BY temp_range
ORDER BY avg_weekly_sales DESC;


-- 10. Top 5 Dates with the Highest Nationwide Weekly Sales
SELECT 
    Date,
    SUM(Weekly_Sales) AS nationwide_total_sales,
    MAX(Holiday_Flag) AS is_holiday_week
FROM sales
GROUP BY Date
ORDER BY nationwide_total_sales DESC
LIMIT 5;
