import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# ==========================================
# 1. CONNECT TO DATABASE
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "ecommerce.db"

if not DB_PATH.exists():
    raise FileNotFoundError(
        "Database not found. Run generate_data.py first."
    )

connection = sqlite3.connect(DB_PATH)

print("\nE-COMMERCE SQL SALES ANALYSIS")
print("=" * 55)

# ==========================================
# 2. TOTAL REVENUE
# ==========================================

revenue_query = """
SELECT
    ROUND(SUM(quantity * unit_price), 2) AS total_revenue
FROM order_items;
"""

revenue = pd.read_sql_query(
    revenue_query, connection
)

print("\nTOTAL REVENUE")
print("-" * 40)
print(f"${revenue.iloc[0, 0]:,.2f}")

# ==========================================
# 3. TOTAL ORDERS AND CUSTOMERS
# ==========================================

orders_query = """
SELECT
    COUNT(DISTINCT order_id) AS total_orders,
    COUNT(DISTINCT customer_id) AS total_customers
FROM orders;
"""

orders = pd.read_sql_query(
    orders_query, connection
)

print("\nORDER AND CUSTOMER OVERVIEW")
print("-" * 40)
print(orders.to_string(index=False))

# ==========================================
# 4. REVENUE BY CATEGORY
# ==========================================

category_query = """
SELECT
    p.category,
    ROUND(SUM(oi.quantity * oi.unit_price), 2)
        AS total_revenue
FROM order_items oi
JOIN products p
    ON oi.product_id = p.product_id
GROUP BY p.category
ORDER BY total_revenue DESC;
"""

category_sales = pd.read_sql_query(
    category_query, connection
)

print("\nREVENUE BY CATEGORY")
print("-" * 40)
print(category_sales.to_string(index=False))

# ==========================================
# 5. TOP 10 PRODUCTS
# ==========================================

products_query = """
SELECT
    p.product_name,
    SUM(oi.quantity) AS units_sold,
    ROUND(SUM(oi.quantity * oi.unit_price), 2)
        AS total_revenue
FROM order_items oi
JOIN products p
    ON oi.product_id = p.product_id
GROUP BY p.product_id, p.product_name
ORDER BY units_sold DESC
LIMIT 10;
"""

top_products = pd.read_sql_query(
    products_query, connection
)

print("\nTOP 10 BEST-SELLING PRODUCTS")
print("-" * 40)
print(top_products.to_string(index=False))

# ==========================================
# 6. REVENUE BY COUNTRY
# ==========================================

country_query = """
SELECT
    c.country,
    ROUND(SUM(oi.quantity * oi.unit_price), 2)
        AS total_revenue
FROM orders o
JOIN customers c
    ON o.customer_id = c.customer_id
JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY c.country
ORDER BY total_revenue DESC;
"""

country_sales = pd.read_sql_query(
    country_query, connection
)

print("\nREVENUE BY COUNTRY")
print("-" * 40)
print(country_sales.to_string(index=False))

# ==========================================
# 7. MONTHLY REVENUE
# ==========================================

monthly_query = """
SELECT
    strftime('%Y-%m', o.order_date) AS month,
    ROUND(SUM(oi.quantity * oi.unit_price), 2)
        AS monthly_revenue
FROM orders o
JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY month
ORDER BY month;
"""

monthly_sales = pd.read_sql_query(
    monthly_query, connection
)

print("\nMONTHLY REVENUE")
print("-" * 40)
print(monthly_sales.to_string(index=False))

# ==========================================
# 8. TOP 10 CUSTOMERS
# ==========================================

customers_query = """
SELECT
    c.customer_id,
    c.customer_name,
    c.country,
    ROUND(SUM(oi.quantity * oi.unit_price), 2)
        AS total_spending
FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY c.customer_id, c.customer_name, c.country
ORDER BY total_spending DESC
LIMIT 10;
"""

top_customers = pd.read_sql_query(
    customers_query, connection
)

print("\nTOP 10 CUSTOMERS BY SPENDING")
print("-" * 40)
print(top_customers.to_string(index=False))

# ==========================================
# 9. BUSINESS INSIGHTS
# ==========================================

print("\nBUSINESS INSIGHTS")
print("-" * 40)

best_category = category_sales.iloc[0]["category"]
best_country = country_sales.iloc[0]["country"]
best_product = top_products.iloc[0]["product_name"]

print(f"Top revenue category: {best_category}")
print(f"Top revenue country: {best_country}")
print(f"Best-selling product: {best_product}")

# ==========================================
# 10. CREATE VISUALIZATIONS
# ==========================================

fig, axes = plt.subplots(2, 2, figsize=(16, 11))

# Revenue by category
axes[0, 0].bar(
    category_sales["category"],
    category_sales["total_revenue"]
)

axes[0, 0].set_title("Revenue by Product Category")
axes[0, 0].set_xlabel("Category")
axes[0, 0].set_ylabel("Revenue ($)")
axes[0, 0].tick_params(axis="x", rotation=20)

# Top products
axes[0, 1].barh(
    top_products["product_name"],
    top_products["units_sold"]
)

axes[0, 1].set_title("Top 10 Best-Selling Products")
axes[0, 1].set_xlabel("Units Sold")
axes[0, 1].invert_yaxis()

# Revenue by country
axes[1, 0].bar(
    country_sales["country"],
    country_sales["total_revenue"]
)

axes[1, 0].set_title("Revenue by Country")
axes[1, 0].set_xlabel("Country")
axes[1, 0].set_ylabel("Revenue ($)")
axes[1, 0].tick_params(axis="x", rotation=35)

# Monthly revenue
axes[1, 1].plot(
    monthly_sales["month"],
    monthly_sales["monthly_revenue"],
    marker="o"
)

axes[1, 1].set_title("Monthly Revenue Trend")
axes[1, 1].set_xlabel("Month")
axes[1, 1].set_ylabel("Revenue ($)")
axes[1, 1].tick_params(axis="x", rotation=75)

plt.suptitle(
    "E-commerce Sales Performance Analysis",
    fontsize=17,
    fontweight="bold"
)

plt.tight_layout()

# ==========================================
# 11. SAVE OUTPUTS
# ==========================================

chart_path = BASE_DIR / "sales_analysis.png"

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

# Export SQL analysis results
category_sales.to_csv(
    BASE_DIR / "category_sales.csv", index=False
)

country_sales.to_csv(
    BASE_DIR / "country_sales.csv", index=False
)

monthly_sales.to_csv(
    BASE_DIR / "monthly_sales.csv", index=False
)

top_products.to_csv(
    BASE_DIR / "top_products.csv", index=False
)

top_customers.to_csv(
    BASE_DIR / "top_customers.csv", index=False
)

connection.close()

print("\n" + "=" * 55)
print("E-COMMERCE ANALYSIS COMPLETED SUCCESSFULLY!")
print(f"Chart saved: {chart_path}")
print("Analysis CSV files exported successfully.")

plt.show()