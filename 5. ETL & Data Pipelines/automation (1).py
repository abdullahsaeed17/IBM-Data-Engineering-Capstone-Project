# Import required libraries for MySQL and PostgreSQL connections
import mysql.connector
import psycopg2


# -------------------- MySQL Connection (Source - Staging) --------------------
# Establish connection to MySQL database
mysql_conn = mysql.connector.connect(
    user='root',
    password='',
    host='localhost',   # better to define it clearly
    database='sales'
)

if mysql_conn.is_connected():
    print("Connected to MySQL (Staging)")

# Create MySQL cursor
cursor_mysql = mysql_conn.cursor()


# -------------------- PostgreSQL Connection (Target - Production) --------------------
# Connection parameters for PostgreSQL
dsn_hostname = '172.21.247.1'
dsn_user = 'postgres'
dsn_pwd = ''
dsn_port = "5432"
dsn_database = "postgres"

# Establish connection to PostgreSQL
psql_conn = psycopg2.connect(
    database=dsn_database,
    user=dsn_user,
    password=dsn_pwd,
    host=dsn_hostname,
    port=dsn_port
)

# Create PostgreSQL cursor
cursor_psql = psql_conn.cursor()


# -------------------- Step 1: Get last inserted row ID --------------------
def get_last_rowid():
    """
    Fetch the latest rowid from the production table.
    This helps us load only new data (incremental load).
    """
    query = "SELECT rowid FROM sales_data ORDER BY rowid DESC LIMIT 1"
    cursor_psql.execute(query)

    result = cursor_psql.fetchone()

    # Handle case when table is empty
    if result is None:
        return 0

    return result[0]


# Get last processed row ID
last_row_id = get_last_rowid()
print("Last row id on production datawarehouse =", last_row_id)


# -------------------- Step 2: Fetch new records from MySQL --------------------
def get_latest_records(rowid):
    """
    Fetch only new records from staging (MySQL)
    where rowid is greater than the last loaded rowid.
    """
    query = f"SELECT * FROM sales_data WHERE rowid > {rowid}"
    cursor_mysql.execute(query)

    rows = cursor_mysql.fetchall()

    return rows


# Fetch new records
new_records = get_latest_records(last_row_id)
print("New rows on staging datawarehouse =", len(new_records))


# -------------------- Step 3: Insert new records into PostgreSQL --------------------
def insert_records(records):
    """
    Insert new records into PostgreSQL.
    Using parameterized queries to avoid SQL injection issues.
    """
    if not records:
        print("No new records to insert.")
        return

    insert_query = "INSERT INTO sales_data VALUES (%s, %s, %s, %s)"  
    #  Adjust number of placeholders based on your table schema

    for row in records:
        cursor_psql.execute(insert_query, row)

    # Commit changes after inserting all records
    psql_conn.commit()


# Insert data
insert_records(new_records)

print("New rows inserted into production datawarehouse =", len(new_records))


# -------------------- Cleanup --------------------
# Close all connections
cursor_mysql.close()
cursor_psql.close()
mysql_conn.close()
psql_conn.close()

print("ETL process completed successfully.")