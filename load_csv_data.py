import mysql.connector
from mysql.connector import Error
import csv
import os

def load_csv_data():
    try:
        connection = mysql.connector.connect(
            host='localhost',
            database='sales_inventory_db',
            user='root',
            password='newpass123'
        )
        
        if connection.is_connected():
            cursor = connection.cursor()
            
            print("🔄 Loading data from CSV files...")
            
            # Load products
            print("📦 Loading products...")
            with open('data/products.csv', 'r', encoding='utf-8') as file:
                csv_reader = csv.DictReader(file)
                for row in csv_reader:
                    try:
                        cursor.execute("""
                            INSERT INTO products 
                            (product_id, name, category, description, price, cost_price, quantity, reorder_level, sku, created_at)
                            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                        """, (
                            int(row['product_id']),
                            row['name'],
                            row['category'],
                            row['description'],
                            float(row['price']),
                            float(row['cost_price']),
                            int(row['quantity']),
                            int(row['reorder_level']),
                            row['sku'],
                            row.get('created_at', None)  # Handle optional field
                        ))
                    except Exception as e:
                        print(f"Error inserting product {row['product_id']}: {e}")
            
            print("✅ Products loaded")
            
            # Load employees
            print("👥 Loading employees...")
            with open('data/employees.csv', 'r', encoding='utf-8') as file:
                csv_reader = csv.DictReader(file)
                for row in csv_reader:
                    try:
                        cursor.execute("""
                            INSERT INTO employees 
                            (employee_id, name, email, phone, role, hire_date, salary)
                            VALUES (%s, %s, %s, %s, %s, %s, %s)
                        """, (
                            int(row['employee_id']),
                            row['name'],
                            row['email'],
                            row['phone'],
                            row['role'],
                            row['hire_date'],
                            float(row['salary'])
                        ))
                    except Exception as e:
                        print(f"Error inserting employee {row['employee_id']}: {e}")
            
            print("✅ Employees loaded")
            
            # Load sales
            print("💰 Loading sales...")
            with open('data/sales.csv', 'r', encoding='utf-8') as file:
                csv_reader = csv.DictReader(file)
                for row in csv_reader:
                    try:
                        cursor.execute("""
                            INSERT INTO sales 
                            (sale_id, product_id, quantity, unit_price, total_amount, sale_date, employee_id, customer_name, payment_method)
                            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                        """, (
                            int(row['sale_id']),
                            int(row['product_id']),
                            int(row['quantity']),
                            float(row['unit_price']),
                            float(row['total_amount']),
                            row['sale_date'],
                            int(row['employee_id']),
                            row['customer_name'],
                            row['payment_method']
                        ))
                    except Exception as e:
                        print(f"Error inserting sale {row['sale_id']}: {e}")
            
            print("✅ Sales loaded")
            
            connection.commit()
            print("🎉 All data loaded successfully!")
            
            # Show counts
            cursor.execute("SELECT COUNT(*) FROM products")
            products_count = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM employees")
            employees_count = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM sales")
            sales_count = cursor.fetchone()[0]
            
            print(f"\n📊 Final Counts:")
            print(f"   Products: {products_count}")
            print(f"   Employees: {employees_count}")
            print(f"   Sales: {sales_count}")
            
    except Error as e:
        print(f"❌ Database error: {e}")
        connection.rollback()
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

if __name__ == "__main__":
    load_csv_data()