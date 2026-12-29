import mysql.connector
from mysql.connector import Error
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Database:
    def __init__(self):
        self.host = os.getenv('DB_HOST', 'localhost')
        self.database = os.getenv('DB_NAME', 'sales_inventory_db')
        self.user = os.getenv('DB_USER', 'root')
        self.password = os.getenv('DB_PASSWORD', 'newpass123')
        
    def get_connection(self):
        try:
            connection = mysql.connector.connect(
                host=self.host,
                database=self.database,
                user=self.user,
                password=self.password
            )
            return connection
        except Error as e:
            print(f"❌ Error connecting to MySQL: {e}")
            return None

    def execute_query(self, query, params=None, fetch=False):
        connection = self.get_connection()
        if connection is None:
            print("❌ No database connection")
            return None
            
        cursor = connection.cursor(dictionary=True)
        try:
            cursor.execute(query, params or ())
            
            if fetch:
                result = cursor.fetchall()
            else:
                connection.commit()
                # For INSERT queries, return the lastrowid
                if query.strip().upper().startswith('INSERT'):
                    result = cursor.lastrowid
                else:
                    # For UPDATE/DELETE, return True if rows were affected
                    result = cursor.rowcount > 0
            
            print(f"✅ Query executed successfully: {query[:50]}...")
            return result
            
        except Error as e:
            print(f"❌ Error executing query: {e}")
            print(f"   Query: {query}")
            print(f"   Params: {params}")
            connection.rollback()
            return None
        finally:
            cursor.close()
            connection.close()

db = Database()