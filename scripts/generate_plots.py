import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# 1. Setup folders
os.makedirs("reports", exist_ok=True)

# Set aesthetic styling
sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 12

print("[INFO] Starting Walmart Sales Visualization Engine...")

# 2. Load the dataset
csv_path = "data/Walmart_Sales.csv"
if not os.path.exists(csv_path):
    # Fallback to current directory just in case
    csv_path = "Walmart_Sales.csv"

if not os.path.exists(csv_path):
    print("[ERROR] Walmart_Sales.csv not found in 'data/' folder or root folder.")
    exit(1)

df = pd.read_csv(csv_path)
print(f"[SUCCESS] Data loaded successfully. Columns: {list(df.columns)}")

# 3. Date conversion and Feature Engineering
df['Date'] = pd.to_datetime(df['Date'], format='%d-%m-%Y')
df['Year'] = df['Date'].dt.year
df['Month'] = df['Date'].dt.month
df['Week'] = df['Date'].dt.isocalendar().week.astype(int)

# ==========================================
# Plot 1: Total Weekly Sales Trend Over Time
# ==========================================
print("[INFO] Plotting Weekly Sales Trend Over Time...")
total_sales_over_time = df.groupby('Date')['Weekly_Sales'].sum().reset_index()

plt.figure(figsize=(15, 6))
plt.plot(total_sales_over_time['Date'], total_sales_over_time['Weekly_Sales'] / 1e6, color='#1f77b4', linewidth=2.5)
plt.title('Walmart Total Weekly Sales Trend (All Stores Combined)', fontsize=16, fontweight='bold', pad=15)
plt.xlabel('Date', fontsize=12)
plt.ylabel('Weekly Sales (in Millions USD)', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig('reports/1_sales_trend_over_time.png', dpi=300)
plt.close()

# ==========================================
# Plot 2: Store-wise Revenue Comparison
# ==========================================
print("[INFO] Plotting Store-wise Revenue Comparison...")
store_sales = df.groupby('Store')['Weekly_Sales'].sum().reset_index()
store_sales['Weekly_Sales_M'] = store_sales['Weekly_Sales'] / 1e6
store_sales_sorted = store_sales.sort_values(by='Weekly_Sales', ascending=False)

plt.figure(figsize=(15, 7))
sns.barplot(data=store_sales_sorted, x='Store', y='Weekly_Sales_M', palette='viridis', order=store_sales_sorted['Store'])
plt.title('Total Walmart Revenue by Store (in Millions USD)', fontsize=16, fontweight='bold', pad=15)
plt.xlabel('Store Number', fontsize=12)
plt.ylabel('Total Sales ($ Millions)', fontsize=12)
plt.xticks(fontsize=10)
plt.tight_layout()
plt.savefig('reports/2_store_sales_comparison.png', dpi=300)
plt.close()

# ==========================================
# Plot 3: Holiday Impact Distribution (Boxplot)
# ==========================================
print("[INFO] Plotting Holiday Impact Analysis...")
plt.figure(figsize=(9, 6))
sns.boxplot(data=df, x='Holiday_Flag', y=df['Weekly_Sales']/1e3, palette=['#3182bd', '#de2d26'])
plt.xticks([0, 1], ['Regular Week', 'Holiday Week'], fontsize=11)
plt.title('Weekly Sales Distribution: Regular vs. Holiday Weeks', fontsize=14, fontweight='bold', pad=12)
plt.xlabel('')
plt.ylabel('Weekly Sales (in Thousands USD)', fontsize=12)
plt.tight_layout()
plt.savefig('reports/3_holiday_impact_comparison.png', dpi=300)
plt.close()

# ==========================================
# Plot 4: Correlation Matrix Heatmap
# ==========================================
print("[INFO] Plotting Correlation Heatmap of Macroeconomic Factors...")
corr_cols = ['Weekly_Sales', 'Temperature', 'Fuel_Price', 'CPI', 'Unemployment', 'Holiday_Flag']
corr_matrix = df[corr_cols].corr()

plt.figure(figsize=(10, 8))
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt='.3f', linewidths=0.5, square=True, annot_kws={"size": 11})
plt.title('Correlation Matrix: Sales vs. Environmental Factors', fontsize=14, fontweight='bold', pad=15)
plt.tight_layout()
plt.savefig('reports/4_correlation_heatmap.png', dpi=300)
plt.close()

# ==========================================
# Plot 5: Scatter Grid for Macroeconomic Factors
# ==========================================
print("[INFO] Plotting Relationship Scatters...")
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# Temp
sns.scatterplot(ax=axes[0, 0], data=df, x='Temperature', y=df['Weekly_Sales']/1e6, alpha=0.4, color='#e6550d')
axes[0, 0].set_title('Temperature vs. Weekly Sales', fontsize=13, fontweight='bold')
axes[0, 0].set_ylabel('Sales (Millions $)')
axes[0, 0].set_xlabel('Temperature (°F)')

# Fuel
sns.scatterplot(ax=axes[0, 1], data=df, x='Fuel_Price', y=df['Weekly_Sales']/1e6, alpha=0.4, color='#2b8cbe')
axes[0, 1].set_title('Fuel Price vs. Weekly Sales', fontsize=13, fontweight='bold')
axes[0, 1].set_ylabel('Sales (Millions $)')
axes[0, 1].set_xlabel('Fuel Price ($/Gallon)')

# CPI
sns.scatterplot(ax=axes[1, 0], data=df, x='CPI', y=df['Weekly_Sales']/1e6, alpha=0.4, color='#31a354')
axes[1, 0].set_title('CPI (Inflation Index) vs. Weekly Sales', fontsize=13, fontweight='bold')
axes[1, 0].set_ylabel('Sales (Millions $)')
axes[1, 0].set_xlabel('Consumer Price Index (CPI)')

# Unemployment
sns.scatterplot(ax=axes[1, 1], data=df, x='Unemployment', y=df['Weekly_Sales']/1e6, alpha=0.4, color='#756bb1')
axes[1, 1].set_title('Unemployment Rate vs. Weekly Sales', fontsize=13, fontweight='bold')
axes[1, 1].set_ylabel('Sales (Millions $)')
axes[1, 1].set_xlabel('Unemployment Rate (%)')

plt.suptitle('Weekly Sales Relationship with External Factors', fontsize=18, fontweight='bold', y=0.98)
plt.tight_layout()
plt.savefig('reports/5_macroeconomic_scatterplots.png', dpi=300)
plt.close()

print("[SUCCESS] Visualizations successfully created!")
print("Saved plots in 'reports/' folder:")
print("   1. 1_sales_trend_over_time.png")
print("   2. 2_store_sales_comparison.png")
print("   3. 3_holiday_impact_comparison.png")
print("   4. 4_correlation_heatmap.png")
print("   5. 5_macroeconomic_scatterplots.png")
