# test_mysql.py
import mysql.connector

try:
    conn = mysql.connector.connect(
        host='localhost',
        database='sales_inventory_db',
        user='root',
        password='your_mysql_password'  # Use your actual password
    )
    print("✅ Direct MySQL connection successful!")
    conn.close()
except Exception as e:
    print(f"❌ Direct MySQL connection failed: {e}")