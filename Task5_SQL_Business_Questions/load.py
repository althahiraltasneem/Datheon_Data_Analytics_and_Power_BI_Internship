import csv
import sqlite3
import glob
import os
from datetime import datetime

# Find CSV file
csv_files = glob.glob("*.csv")

if not csv_files:
    raise FileNotFoundError(
        "No CSV file found. Place the Superstore CSV in this folder."
    )

csv_file = csv_files[0]
database = "shop.db"


# Safely get text values
def get_text(row, column):
    value = row.get(column)
    return str(value).strip() if value is not None else ""


# Convert dates
def clean_date(value):
    if not value:
        return None

    for fmt in ("%m/%d/%Y", "%d-%m-%Y", "%Y-%m-%d"):
        try:
            return datetime.strptime(
                value.strip(), fmt
            ).strftime("%Y-%m-%d")
        except ValueError:
            continue

    return None


# Convert numeric values
def number(value):
    try:
        return float(str(value).replace(",", "").strip())
    except (ValueError, AttributeError):
        return 0.0


# Connect to SQLite database
connection = sqlite3.connect(database)
cursor = connection.cursor()

# Enable foreign key support
cursor.execute("PRAGMA foreign_keys = ON")

# Create database tables
cursor.executescript("""
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS customers;

CREATE TABLE customers (
    customer_id TEXT PRIMARY KEY,
    customer_name TEXT,
    segment TEXT
);

CREATE TABLE orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    row_id INTEGER,
    order_id TEXT,
    order_date TEXT,
    ship_date TEXT,
    ship_mode TEXT,
    customer_id TEXT,
    country TEXT,
    city TEXT,
    state TEXT,
    region TEXT,
    product_id TEXT,
    category TEXT,
    sub_category TEXT,
    product_name TEXT,
    sales REAL,
    quantity INTEGER,
    discount REAL,
    profit REAL
);
""")

# Read CSV file
with open(
    csv_file, "r", encoding="utf-8-sig", newline=""
) as file:

    reader = csv.DictReader(file)

    # Check required columns
    required_columns = [
        "Customer ID",
        "Customer Name",
        "Segment",
        "Order ID",
        "Sales",
        "Profit"
    ]

    actual_columns = reader.fieldnames or []

    missing = [
        col for col in required_columns
        if col not in actual_columns
    ]

    if missing:
        raise ValueError(
            f"Missing CSV columns: {missing}. "
            f"Available columns: {actual_columns}"
        )

    for row in reader:

        customer_id = get_text(row, "Customer ID")

        if customer_id:
            cursor.execute("""
                INSERT OR IGNORE INTO customers
                (customer_id, customer_name, segment)
                VALUES (?, ?, ?)
            """, (
                customer_id,
                get_text(row, "Customer Name"),
                get_text(row, "Segment")
            ))

        cursor.execute("""
            INSERT INTO orders (
                row_id,
                order_id,
                order_date,
                ship_date,
                ship_mode,
                customer_id,
                country,
                city,
                state,
                region,
                product_id,
                category,
                sub_category,
                product_name,
                sales,
                quantity,
                discount,
                profit
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?,
                    ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            int(number(row.get("Row ID"))),
            get_text(row, "Order ID"),
            clean_date(get_text(row, "Order Date")),
            clean_date(get_text(row, "Ship Date")),
            get_text(row, "Ship Mode"),
            customer_id,
            get_text(row, "Country"),
            get_text(row, "City"),
            get_text(row, "State"),
            get_text(row, "Region"),
            get_text(row, "Product ID"),
            get_text(row, "Category"),
            get_text(row, "Sub-Category"),
            get_text(row, "Product Name"),
            number(row.get("Sales")),
            int(number(row.get("Quantity"))),
            number(row.get("Discount")),
            number(row.get("Profit"))
        ))

# Save database
connection.commit()

# Display database summary
cursor.execute("SELECT COUNT(*) FROM orders")
total_rows = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM customers")
total_customers = cursor.fetchone()[0]

cursor.execute("SELECT SUM(sales) FROM orders")
total_sales = cursor.fetchone()[0] or 0

cursor.execute("SELECT SUM(profit) FROM orders")
total_profit = cursor.fetchone()[0] or 0

print("\n========== DATABASE SUMMARY ==========")
print("Database created successfully!")
print("Database:", database)
print("CSV file:", os.path.basename(csv_file))
print("Total records:", total_rows)
print("Total customers:", total_customers)
print("Total sales: $", round(total_sales, 2))
print("Total profit: $", round(total_profit, 2))
print("======================================")

connection.close()