-- RetailOps Intelligence System
-- SQL Analysis Queries
-- Purpose: Business KPI, sales, profitability, and operational analysis

------------------------------------------------------------
-- 1. Total Revenue, Gross Profit, and Gross Margin
------------------------------------------------------------

SELECT
    ROUND(SUM(line_total), 2) AS total_revenue,
    ROUND(SUM(gross_profit), 2) AS total_gross_profit,
    ROUND((SUM(gross_profit) / SUM(line_total)) * 100, 2) AS gross_margin_percentage
FROM order_details;

------------------------------------------------------------
-- 2. Monthly Revenue Trends
------------------------------------------------------------

SELECT
    substr(order_date, -4) AS year,
    printf('%02d',
        CAST(
            substr(order_date, instr(order_date, '/') + 1,
            instr(substr(order_date, instr(order_date, '/') + 1), '/') - 1)
        AS INTEGER)
    ) AS month,
    ROUND(SUM(order_details.line_total), 2) AS monthly_revenue
FROM orders
JOIN order_details
    ON orders.order_id = order_details.order_id
GROUP BY year, month
ORDER BY year, month;

------------------------------------------------------------
-- 3. Regional Revenue Performance
------------------------------------------------------------

SELECT
    regions.region_name,
    ROUND(SUM(order_details.line_total), 2) AS regional_revenue,
    ROUND(SUM(order_details.gross_profit), 2) AS regional_gross_profit,
    ROUND(
        (SUM(order_details.gross_profit) / SUM(order_details.line_total)) * 100,
        2
    ) AS gross_margin_percentage
FROM orders
JOIN order_details
    ON orders.order_id = order_details.order_id
JOIN regions
    ON orders.region_id = regions.region_id
GROUP BY regions.region_name
ORDER BY regional_revenue DESC;

------------------------------------------------------------
-- 4. Product Category Performance
------------------------------------------------------------

SELECT
    categories.category_name,
    ROUND(SUM(order_details.line_total), 2) AS category_revenue,
    ROUND(SUM(order_details.gross_profit), 2) AS category_gross_profit,
    ROUND(
        (SUM(order_details.gross_profit) / SUM(order_details.line_total)) * 100,
        2
    ) AS gross_margin_percentage,
    SUM(order_details.quantity) AS units_sold
FROM order_details
JOIN products
    ON order_details.product_id = products.product_id
JOIN categories
    ON products.category_id = categories.category_id
GROUP BY categories.category_name
ORDER BY category_revenue DESC;

------------------------------------------------------------
-- 5. Sales Representative Performance
------------------------------------------------------------

SELECT
    sales_reps.sales_rep_name,
    regions.region_name,
    ROUND(SUM(order_details.line_total), 2) AS total_revenue,
    ROUND(SUM(order_details.gross_profit), 2) AS total_gross_profit,
    ROUND(
        (SUM(order_details.gross_profit) / SUM(order_details.line_total)) * 100,
        2
    ) AS gross_margin_percentage,
    COUNT(DISTINCT orders.order_id) AS total_orders
FROM orders
JOIN order_details
    ON orders.order_id = order_details.order_id
JOIN sales_reps
    ON orders.sales_rep_id = sales_reps.sales_rep_id
JOIN regions
    ON sales_reps.region_id = regions.region_id
GROUP BY sales_reps.sales_rep_name, regions.region_name
ORDER BY total_revenue DESC;