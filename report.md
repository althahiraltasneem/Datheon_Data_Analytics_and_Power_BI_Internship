# Task 5: Business Questions with SQL

## 1. Project Overview

This project analyzes Superstore sales data using Python, SQLite, and SQL.

The main objective is to identify sales trends, understand customer purchasing behaviour, evaluate product performance, and generate useful business insights.

## 2. Tools and Technologies

- Python
- SQLite
- SQL
- VS Code

## 3. Database Information

Database Name: shop.db

Tables:
- customers
- orders

Total Records: 10,800

Total Customers: 793

## 4. Business Questions and Results

### Basic SQL Analysis

**Q1. How many sales records are there?**

Result: 10,800 records.

**Q2. What is the total sales amount?**

Result: $2,297,200.86.

**Q3. What is the total profit?**

Result: $286,397.02.

**Q4. Who are the top 10 customers by sales?**

| Customer | Total Sales |
|---|---:|
| Sean Miller | $25,043.05 |
| Tamara Chand | $19,052.22 |
| Raymond Buch | $15,117.34 |
| Tom Ashbrook | $14,595.62 |
| Adrian Barton | $14,473.57 |
| Ken Lonsdale | $14,175.23 |
| Sanjit Chand | $14,142.33 |
| Hunter Lopez | $12,873.30 |
| Sanjit Engle | $12,209.44 |
| Christopher Conant | $12,129.07 |

### GROUP BY and HAVING Analysis

**Q5. Which product categories have sales above $100,000?**

| Category | Total Sales |
|---|---:|
| Technology | $836,154.03 |
| Furniture | $741,999.80 |
| Office Supplies | $719,047.03 |

**Q6. Which regions have total profit above $10,000?**

| Region | Total Profit |
|---|---:|
| West | $108,418.45 |
| East | $91,522.78 |
| South | $46,749.43 |
| Central | $39,706.36 |

**Q7. Which customer segments have more than 1,000 order records?**

| Segment | Order Records |
|---|---:|
| Consumer | 5,191 |
| Corporate | 3,020 |
| Home Office | 1,783 |

### Advanced SQL Analysis

**Q8. How do yearly sales change compared with the previous year?**

| Year | Total Sales | Growth |
|---|---:|---:|
| 2015 | $484,247.50 | - |
| 2016 | $470,532.51 | -2.83% |
| 2017 | $609,205.60 | 29.47% |
| 2018 | $733,215.26 | 20.36% |

**Q9. What is the sales ranking of each customer?**

The query ranked 793 customers according to their total sales.

- Rank 1: Sean Miller – $25,043.05
- Rank 2: Tamara Chand – $19,052.22
- Rank 3: Raymond Buch – $15,117.34

**Q10. Which subcategories perform best within each category?**

| Category | Top Subcategory | Total Sales |
|---|---|---:|
| Furniture | Chairs | $328,449.10 |
| Office Supplies | Storage | $223,843.61 |
| Technology | Phones | $330,007.05 |

## 5. SQL Concepts Used

- SELECT and WHERE
- COUNT() and SUM()
- ORDER BY
- GROUP BY and HAVING
- JOIN
- Common Table Expressions (CTEs)
- Window Functions
- RANK()
- LAG()

## 6. Key Business Insights

1. The business generated total sales of approximately $2.30 million and total profit of approximately $286,397.
2. Technology was the highest-selling product category.
3. The West region generated the highest profit.
4. Consumer customers contributed the largest number of order records.
5. Sales declined slightly in 2016 but increased significantly in 2017 and 2018.
6. Phones, Chairs, and Storage were the leading subcategories in their respective categories.
7. Sean Miller was the highest-spending customer in the analysis.

## 7. Strategic Recommendations

- Focus on promoting high-performing technology products.
- Study successful sales strategies in the West region.
- Develop customer loyalty programs to retain valuable customers.
- Investigate the decline in sales during 2016.
- Maintain sufficient stock of popular products such as phones, chairs, and storage items.
- Use yearly sales trends to improve future business planning.

## 8. Conclusion

This project demonstrates how SQL can be used to analyze business data and answer practical business questions.

By using SQLite, Python, joins, aggregate functions, and window functions, the project identifies important sales trends, customer patterns, and product performance.

The findings can help businesses make informed decisions and improve their sales strategies.