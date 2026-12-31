import sqlite3

# Connect to database
connection = sqlite3.connect("shop.db")
cursor = connection.cursor()

# Read SQL queries
with open("questions.sql", "r", encoding="utf-8") as file:
    sql_content = file.read()

# Split and execute each query
queries = [
    query.strip()
    for query in sql_content.split(";")
    if query.strip()
]

for number, query in enumerate(queries, start=1):
    print("\n" + "=" * 60)
    print(f"QUERY {number}")
    print("=" * 60)

    try:
        cursor.execute(query)

        if cursor.description:
            columns = [item[0] for item in cursor.description]
            rows = cursor.fetchall()

            print(" | ".join(columns))
            print("-" * 60)

            for row in rows:
                print(" | ".join(str(value) for value in row))

            print(f"\nRows returned: {len(rows)}")
        else:
            print("Query executed successfully.")

    except sqlite3.Error as error:
        print("SQL Error:", error)

connection.close()
print("\nAll queries processed!")