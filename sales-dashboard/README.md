# Sales Data Dashboard & Trend Analysis

![Python](https://img.shields.io/badge/Python-3.8+-blue) ![Pandas](https://img.shields.io/badge/Pandas-✓-green) ![Matplotlib](https://img.shields.io/badge/Matplotlib-✓-orange) ![Status](https://img.shields.io/badge/Status-Complete-brightgreen)

A complete data analysis project that cleans 6 months of retail sales data and generates a 9-panel business intelligence dashboard with actionable insights.

---

## Project Overview

Real-world sales data is messy — duplicates, nulls, inconsistent formatting. This project demonstrates the full data analyst workflow: ingesting raw CSV data, cleaning it thoroughly with Pandas, performing EDA, and generating a polished multi-panel dashboard that communicates findings clearly to stakeholders.

---

## Tech Stack

| Tool | Purpose |
|---|---|
| Python 3.8+ | Core language |
| Pandas | Data loading, cleaning, aggregation |
| NumPy | Numerical operations |
| Matplotlib | Dashboard charts and plots |
| Seaborn | Heatmap visualizations |
| Jupyter Notebook | Interactive analysis |

---

## Dataset

2,000+ retail transactions across 6 months (July 2023 – January 2024) with:

- 5 product categories: Electronics, Clothing, Groceries, Furniture, Sports
- 4 regions: North, South, East, West
- Features: date, category, product, region, quantity, unit_price, discount_pct, revenue
- Intentional data quality issues: missing values, duplicates, inconsistent formatting

---

## Data Cleaning Steps

1. **Duplicate removal** — dropped 30 exact duplicate rows
2. **Standardized text** — stripped whitespace and applied title case to category names
3. **Date formatting** — converted to `datetime` for time-series analysis
4. **Null handling** — recalculated missing revenue from quantity × price × discount; median imputation for quantity
5. **Validation** — removed rows with zero or negative revenue

---

## Dashboard Panels (9 Charts)

| Panel | Chart Type | Insight |
|---|---|---|
| Monthly Revenue Trend | Line + Fill | Revenue growth over 7 months |
| Revenue by Category | Horizontal Bar | Top-performing product segments |
| Regional Share | Pie Chart | Geographic revenue distribution |
| Top 10 Products | Horizontal Bar | Best-selling individual products |
| Category × Month Heatmap | Heatmap | Seasonal performance by category |
| Order Quantity Distribution | Histogram | Typical order size |
| Discount Impact | Bar Chart | Effect of discount levels on revenue |
| Day-of-Week Pattern | Bar Chart | Weekday vs weekend sales |
| Region × Category | Grouped Bar | Cross-dimensional analysis |

---

## Sample Insights

- **Electronics** drives the highest revenue despite lower order frequency
- **Weekend sales** (Sat–Sun) outperform weekdays by ~18%
- **20% discounts** reduce average order value significantly — diminishing return beyond 15%
- **North region** leads overall, but **South** dominates Groceries

---

## How to Run

```bash
git clone https://github.com/mahipatel1126/sales-dashboard.git
cd sales-dashboard
pip install -r requirements.txt
python sales_dashboard.py
# Dashboard saved as sales_dashboard.png
```

---

## Output Files

- `raw_sales_data.csv` — Raw generated dataset (with intentional quality issues)
- `cleaned_sales_data.csv` — Cleaned and processed data
- `sales_dashboard.png` — 9-panel business dashboard

---

## Author

**Mahi Patel**
B.Tech Computer Engineering, CHARUSAT
GitHub: [mahipatel1126](https://github.com/mahipatel1126)
