# check_password.py 
from app.db import db

# Let's see what connection details are being used
connection = db.get_connection()
if connection:
    print("✅ Connection successful!")
    cursor = connection.cursor()
    cursor.execute("SELECT USER()")  # Fixed SQL syntax
    result = cursor.fetchone()
    print(f"Connected as: {result[0]}")
    cursor.close()
    connection.close()