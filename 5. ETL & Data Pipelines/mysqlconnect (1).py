# Install it using: pip install mysql-connector-python

import mysql.connector
import os

# -------------------- Database Connection --------------------
# It's a good practice to store sensitive data like passwords
# in environment variables instead of hardcoding them

db_config = {
    "user": os.getenv("DB_USER", "<USERNAME>"),
    "password": os.getenv("DB_PASSWORD", "<PASSWORD>"),
    "host": os.getenv("DB_HOST", "<HOST>"),
    "database": os.getenv("DB_NAME", "sales")
}

# Establish connection to MySQL
connection = mysql.connector.connect(**db_config)

if connection.is_connected():
    print("Connected to MySQL")

# Create cursor
cursor = connection.cursor()


# -------------------- Create Table --------------------
# Create products table if it doesn't already exist
create_table_query = """
CREATE TABLE IF NOT EXISTS products(
    rowid INT AUTO_INCREMENT PRIMARY KEY,
    product VARCHAR(255) NOT NULL,
    category VARCHAR(255) NOT NULL
)
"""

cursor.execute(create_table_query)
print("Table created or already exists")


# -------------------- Insert Data --------------------
# Insert sample data into products table
insert_query = """
INSERT INTO products(product, category)
VALUES (%s, %s)
"""

data = [
    ("Television", "Electronics"),
    ("Laptop", "Electronics"),
    ("Mobile", "Electronics")
]

cursor.executemany(insert_query, data)
connection.commit()

print("Data inserted successfully")


# -------------------- Query Data --------------------
# Fetch all records from products table
select_query = "SELECT * FROM products"

cursor.execute(select_query)

print("Products table data:")
for row in cursor.fetchall():
    print(row)


# -------------------- Cleanup --------------------
# Always close cursor and connection
cursor.close()
connection.close()

print("Connection closed")