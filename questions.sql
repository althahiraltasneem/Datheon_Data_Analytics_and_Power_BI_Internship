-- TASK 5: BUSINESS QUESTIONS WITH SQL
-- Database: shop.db

-- ==========================================
-- EASY QUESTIONS
-- ==========================================

-- Q1. How many sales records are there?
SELECT COUNT(*) AS total_records
FROM orders;


-- Q2. What is the total sales amount?
SELECT ROUND(SUM(sales), 2) AS total_sales
FROM orders;


-- Q3. What is the total profit?
SELECT ROUND(SUM(profit), 2) AS total_profit
FROM orders;


-- Q4. Who are the top 10 customers by sales?
-- This query uses JOIN to connect customers and orders.
SELECT
    c.customer_id,
    c.customer_name,
    ROUND(SUM(o.sales), 2) AS total_sales
FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.customer_name
ORDER BY total_sales DESC
LIMIT 10;


-- ==========================================
-- GROUP BY AND HAVING QUESTIONS
-- ==========================================

-- Q5. Which product categories have sales above $100,000?
SELECT
    category,
    ROUND(SUM(sales), 2) AS total_sales
FROM orders
GROUP BY category
HAVING SUM(sales) > 100000
ORDER BY total_sales DESC;


-- Q6. Which regions have total profit above $10,000?
SELECT
    region,
    ROUND(SUM(profit), 2) AS total_profit
FROM orders
GROUP BY region
HAVING SUM(profit) > 10000
ORDER BY total_profit DESC;


-- Q7. Which customer segments have more than 1,000 orders?
SELECT
    c.segment,
    COUNT(o.id) AS order_records
FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
GROUP BY c.segment
HAVING COUNT(o.id) > 1000
ORDER BY order_records DESC;


-- ==========================================
-- ADVANCED QUESTIONS: WITH AND WINDOW FUNCTIONS
-- ==========================================

-- Q8. How do yearly sales change compared with the previous year?
WITH yearly_sales AS (
    SELECT
        strftime('%Y', order_date) AS sales_year,
        SUM(sales) AS total_sales
    FROM orders
    WHERE order_date IS NOT NULL
    GROUP BY strftime('%Y', order_date)
)
SELECT
    sales_year,
    ROUND(total_sales, 2) AS total_sales,
    ROUND(
        LAG(total_sales) OVER (ORDER BY sales_year), 2
    ) AS previous_year_sales,
    ROUND(
        (total_sales - LAG(total_sales) OVER (ORDER BY sales_year))
        * 100.0 /
        NULLIF(LAG(total_sales) OVER (ORDER BY sales_year), 0),
        2
    ) AS growth_percentage
FROM yearly_sales
ORDER BY sales_year;


-- Q9. What is the sales ranking of each customer?
WITH customer_sales AS (
    SELECT
        c.customer_id,
        c.customer_name,
        SUM(o.sales) AS total_sales
    FROM customers c
    JOIN orders o
        ON c.customer_id = o.customer_id
    GROUP BY c.customer_id, c.customer_name
)
SELECT
    customer_name,
    ROUND(total_sales, 2) AS total_sales,
    RANK() OVER (ORDER BY total_sales DESC) AS sales_rank
FROM customer_sales
ORDER BY sales_rank;


-- Q10. Which subcategories perform best within each category?
WITH subcategory_sales AS (
    SELECT
        category,
        sub_category,
        SUM(sales) AS total_sales
    FROM orders
    GROUP BY category, sub_category
)
SELECT
    category,
    sub_category,
    ROUND(total_sales, 2) AS total_sales,
    RANK() OVER (
        PARTITION BY category
        ORDER BY total_sales DESC
    ) AS category_rank
FROM subcategory_sales
ORDER BY category, category_rank;