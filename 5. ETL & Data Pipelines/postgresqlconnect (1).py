# This program requires psycopg2
# Install it using: pip install psycopg2

import psycopg2
import os

# -------------------- Database Connection --------------------
# Never hardcode credentials in your code
# Use environment variables instead

db_config = {
    "database": os.getenv("DB_NAME", "sales"),
    "user": os.getenv("DB_USER", "<USERNAME>"),
    "password": os.getenv("DB_PASSWORD", "<PASSWORD>"),
    "host": os.getenv("DB_HOST", "<HOST>"),
    "port": os.getenv("DB_PORT", "5432")
}

# Establish connection
conn = psycopg2.connect(**db_config)

print("Connected to PostgreSQL")

# Create cursor
cursor = conn.cursor()


# -------------------- Create Table --------------------
create_table_query = """
CREATE TABLE IF NOT EXISTS products(
    rowid INTEGER PRIMARY KEY,
    product VARCHAR(255) NOT NULL,
    category VARCHAR(255) NOT NULL
)
"""

cursor.execute(create_table_query)
print("Table created or already exists")


# -------------------- Insert Data --------------------
# Use parameterized queries instead of hardcoding values
insert_query = """
INSERT INTO products(rowid, product, category)
VALUES (%s, %s, %s)
ON CONFLICT (rowid) DO NOTHING
"""

data = [
    (1, 'Television', 'Electronics'),
    (2, 'Laptop', 'Electronics'),
    (3, 'Mobile', 'Electronics')
]

cursor.executemany(insert_query, data)
conn.commit()

print("Initial data inserted")


# -------------------- Insert Multiple Records --------------------
list_of_records = [
    (5, 'Mobile', 'Electronics'),
    (6, 'Mobile', 'Electronics')
]

cursor.executemany(insert_query, list_of_records)
conn.commit()

print("Additional records inserted")


# -------------------- Query Data --------------------
select_query = "SELECT * FROM products"

cursor.execute(select_query)
rows = cursor.fetchall()

print("Products table data:")
for row in rows:
    print(row)


# -------------------- Cleanup --------------------
cursor.close()
conn.close()

print("Connection closed")