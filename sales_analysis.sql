-- ==========================================
-- E-COMMERCE SQL SALES ANALYSIS
-- ==========================================


-- QUERY: 1. Total Revenue

SELECT
    ROUND(SUM(oi.quantity * oi.unit_price), 2)
        AS total_revenue
FROM order_items oi;


-- QUERY: 2. Total Orders and Customers

SELECT
    COUNT(DISTINCT o.order_id) AS total_orders,
    COUNT(DISTINCT o.customer_id) AS total_customers
FROM orders o;


-- QUERY: 3. Revenue by Product Category

SELECT
    p.category,
    ROUND(SUM(oi.quantity * oi.unit_price), 2)
        AS total_revenue
FROM order_items oi
JOIN products p
    ON oi.product_id = p.product_id
GROUP BY p.category
ORDER BY total_revenue DESC;


-- QUERY: 4. Top 10 Best-Selling Products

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


-- QUERY: 5. Revenue by Country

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


-- QUERY: 6. Monthly Revenue

SELECT
    strftime('%Y-%m', o.order_date) AS month,
    ROUND(SUM(oi.quantity * oi.unit_price), 2)
        AS monthly_revenue
FROM orders o
JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY month
ORDER BY month;


-- QUERY: 7. Top 10 Customers by Spending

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
