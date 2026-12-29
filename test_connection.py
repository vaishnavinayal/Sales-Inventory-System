# test_connection.py
from app.db import db

print("Testing database connection...")
connection = db.get_connection()

if connection and connection.is_connected():
    print("✅ Database connection successful!")
    
    # Test a simple query
    cursor = connection.cursor()
    cursor.execute("SELECT COUNT(*) as count FROM users")
    result = cursor.fetchone()
    print(f"✅ Users table has {result[0]} records")
    
    cursor.close()
    connection.close()
else:
    print("❌ Database connection failed!")