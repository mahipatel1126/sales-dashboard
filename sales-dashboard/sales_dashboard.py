# =============================================================
# Sales Data Dashboard & Trend Analysis
# Author: Mahi Patel
# Tools: Python, Pandas, NumPy, Matplotlib, Seaborn
# =============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

np.random.seed(42)

# ── 1. GENERATE REALISTIC SALES DATASET ──────────────────────
def generate_sales_data():
    dates = pd.date_range(start='2023-07-01', end='2024-01-31', freq='D')
    categories = ['Electronics', 'Clothing', 'Groceries', 'Furniture', 'Sports']
    regions    = ['North', 'South', 'East', 'West']
    products   = {
        'Electronics': ['Laptop', 'Smartphone', 'Headphones', 'Tablet'],
        'Clothing':    ['T-Shirt', 'Jeans', 'Jacket', 'Shoes'],
        'Groceries':   ['Rice', 'Oil', 'Flour', 'Sugar'],
        'Furniture':   ['Chair', 'Table', 'Sofa', 'Shelf'],
        'Sports':      ['Cricket Bat', 'Football', 'Yoga Mat', 'Dumbbells']
    }
    prices = {
        'Laptop':9999,'Smartphone':7499,'Headphones':1299,'Tablet':4999,
        'T-Shirt':499,'Jeans':999,'Jacket':1499,'Shoes':1299,
        'Rice':120,'Oil':180,'Flour':60,'Sugar':50,
        'Chair':2999,'Table':4999,'Sofa':14999,'Shelf':1999,
        'Cricket Bat':799,'Football':399,'Yoga Mat':499,'Dumbbells':1199
    }

    rows = []
    for _ in range(2000):
        cat      = np.random.choice(categories)
        product  = np.random.choice(products[cat])
        region   = np.random.choice(regions)
        date     = np.random.choice(dates)
        qty      = np.random.randint(1, 15)
        price    = prices[product] * np.random.uniform(0.9, 1.1)
        discount = np.random.choice([0, 0, 0, 5, 10, 15, 20], p=[0.4,0.2,0.1,0.1,0.1,0.05,0.05])
        revenue  = qty * price * (1 - discount/100)
        rows.append([date, cat, product, region, qty, round(price,2), discount, round(revenue,2)])

    df = pd.DataFrame(rows, columns=['date','category','product','region','quantity','unit_price','discount_pct','revenue'])

    # Introduce realistic issues for cleaning demo
    df.loc[df.sample(frac=0.02).index, 'revenue']  = np.nan
    df.loc[df.sample(frac=0.01).index, 'quantity'] = np.nan
    df.loc[df.sample(frac=0.01).index, 'category'] = '  electronics '   # dirty
    df = pd.concat([df, df.sample(30)], ignore_index=True)               # duplicates
    return df

raw_df = generate_sales_data()
raw_df.to_csv('raw_sales_data.csv', index=False)
print("Raw dataset shape:", raw_df.shape)
print("\nSample dirty rows:")
print(raw_df[raw_df['category'].str.strip() != raw_df['category']].head(3))

# ── 2. DATA CLEANING ─────────────────────────────────────────
df = raw_df.copy()

print(f"\nBefore cleaning: {len(df)} rows, {df.duplicated().sum()} duplicates, {df.isnull().sum().sum()} nulls")

df.drop_duplicates(inplace=True)
df['category'] = df['category'].str.strip().str.title()
df['date'] = pd.to_datetime(df['date'])
df['revenue'].fillna(df['quantity'] * df['unit_price'] * (1 - df['discount_pct']/100), inplace=True)
df['quantity'].fillna(df['quantity'].median(), inplace=True)
df.dropna(inplace=True)
df = df[df['revenue'] > 0]

print(f"After cleaning:  {len(df)} rows, {df.duplicated().sum()} duplicates, {df.isnull().sum().sum()} nulls")

df['month']       = df['date'].dt.to_period('M').astype(str)
df['month_num']   = df['date'].dt.month
df['day_of_week'] = df['date'].dt.day_name()

df.to_csv('cleaned_sales_data.csv', index=False)
print("\nCleaned data saved: cleaned_sales_data.csv")

# ── 3. EDA & DASHBOARD ───────────────────────────────────────
fig = plt.figure(figsize=(20, 14))
fig.suptitle('Sales Data Dashboard — 6-Month Trend Analysis', fontsize=18, fontweight='bold', y=0.98)

colors = ['#2ecc71','#3498db','#e74c3c','#f39c12','#9b59b6']

# (A) Monthly revenue trend
ax1 = fig.add_subplot(3, 3, 1)
monthly = df.groupby('month')['revenue'].sum().reset_index()
ax1.plot(monthly['month'], monthly['revenue']/1e6, marker='o', color='#2ecc71', linewidth=2.5, markersize=6)
ax1.fill_between(range(len(monthly)), monthly['revenue']/1e6, alpha=0.2, color='#2ecc71')
ax1.set_title('Monthly Revenue Trend')
ax1.set_ylabel('Revenue (₹ Millions)')
ax1.set_xticks(range(len(monthly)))
ax1.set_xticklabels(monthly['month'], rotation=45, ha='right', fontsize=8)
ax1.grid(axis='y', alpha=0.3)

# (B) Revenue by category
ax2 = fig.add_subplot(3, 3, 2)
cat_rev = df.groupby('category')['revenue'].sum().sort_values(ascending=True)
bars = ax2.barh(cat_rev.index, cat_rev.values/1e3, color=colors)
ax2.set_title('Revenue by Category (₹ Thousands)')
ax2.set_xlabel('Revenue (₹K)')
for bar, val in zip(bars, cat_rev.values/1e3):
    ax2.text(bar.get_width() + 10, bar.get_y() + bar.get_height()/2,
             f'₹{val:,.0f}K', va='center', fontsize=8)

# (C) Regional performance
ax3 = fig.add_subplot(3, 3, 3)
region_rev = df.groupby('region')['revenue'].sum()
wedges, texts, autotexts = ax3.pie(region_rev, labels=region_rev.index,
    autopct='%1.1f%%', colors=['#3498db','#e74c3c','#f39c12','#2ecc71'],
    startangle=90)
ax3.set_title('Revenue Share by Region')

# (D) Top 10 products
ax4 = fig.add_subplot(3, 3, 4)
top_prod = df.groupby('product')['revenue'].sum().nlargest(10).sort_values()
ax4.barh(top_prod.index, top_prod.values/1e3, color='#3498db', alpha=0.8)
ax4.set_title('Top 10 Products by Revenue')
ax4.set_xlabel('Revenue (₹K)')

# (E) Category heatmap by month
ax5 = fig.add_subplot(3, 3, 5)
pivot = df.pivot_table(values='revenue', index='category', columns='month', aggfunc='sum', fill_value=0)
sns.heatmap(pivot/1e3, annot=True, fmt='.0f', cmap='YlGnBu', ax=ax5, cbar_kws={'label':'₹K'})
ax5.set_title('Revenue Heatmap: Category × Month')
ax5.set_xlabel('')
ax5.tick_params(axis='x', rotation=45)

# (F) Order quantity distribution
ax6 = fig.add_subplot(3, 3, 6)
ax6.hist(df['quantity'], bins=20, color='#9b59b6', edgecolor='white', alpha=0.8)
ax6.set_title('Order Quantity Distribution')
ax6.set_xlabel('Units per Order')
ax6.set_ylabel('Frequency')
ax6.axvline(df['quantity'].mean(), color='red', linestyle='--', label=f"Mean: {df['quantity'].mean():.1f}")
ax6.legend()

# (G) Discount impact on revenue
ax7 = fig.add_subplot(3, 3, 7)
disc_rev = df.groupby('discount_pct')['revenue'].mean()
ax7.bar(disc_rev.index.astype(str), disc_rev.values/1e3, color='#e74c3c', alpha=0.8)
ax7.set_title('Avg Revenue by Discount Level')
ax7.set_xlabel('Discount %')
ax7.set_ylabel('Avg Revenue (₹K)')

# (H) Day-of-week sales pattern
ax8 = fig.add_subplot(3, 3, 8)
day_order = ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
dow_rev = df.groupby('day_of_week')['revenue'].sum().reindex(day_order)
ax8.bar(range(7), dow_rev.values/1e3, color=['#3498db' if d not in ['Saturday','Sunday'] else '#e74c3c' for d in day_order])
ax8.set_title('Revenue by Day of Week')
ax8.set_xticks(range(7))
ax8.set_xticklabels([d[:3] for d in day_order])
ax8.set_ylabel('Revenue (₹K)')

# (I) Region × Category grouped bar
ax9 = fig.add_subplot(3, 3, 9)
reg_cat = df.groupby(['region','category'])['revenue'].sum().unstack(fill_value=0)
reg_cat.div(1e3).plot(kind='bar', ax=ax9, colormap='Set2', width=0.7)
ax9.set_title('Revenue by Region & Category')
ax9.set_xlabel('Region')
ax9.set_ylabel('Revenue (₹K)')
ax9.tick_params(axis='x', rotation=0)
ax9.legend(loc='upper right', fontsize=7)

plt.tight_layout()
plt.savefig('sales_dashboard.png', dpi=150, bbox_inches='tight')
plt.close()
print("\nDashboard saved: sales_dashboard.png")

# ── 4. INSIGHT SUMMARY ───────────────────────────────────────
print("\n" + "="*55)
print("         KEY BUSINESS INSIGHTS")
print("="*55)
print(f"Total Revenue:        ₹{df['revenue'].sum()/1e6:.2f} Million")
print(f"Total Orders:         {len(df):,}")
print(f"Avg Order Value:      ₹{df['revenue'].mean():,.0f}")
top_cat    = df.groupby('category')['revenue'].sum().idxmax()
top_region = df.groupby('region')['revenue'].sum().idxmax()
top_prod   = df.groupby('product')['revenue'].sum().idxmax()
best_month = df.groupby('month')['revenue'].sum().idxmax()
print(f"Top Category:         {top_cat}")
print(f"Top Region:           {top_region}")
print(f"Best-Selling Product: {top_prod}")
print(f"Best Month:           {best_month}")
print(f"Avg Discount Given:   {df['discount_pct'].mean():.1f}%")
print("="*55)
print("\nDone! Open sales_dashboard.png to view the full dashboard.")
