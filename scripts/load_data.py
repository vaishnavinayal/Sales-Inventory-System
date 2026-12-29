import mysql.connector
from mysql.connector import Error
import csv
import os
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

def create_connection():
    try:
        connection = mysql.connector.connect(
            host='localhost',
            database='sales_inventory_db',
            user='root',
            password='newpass123'
        )
        return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

def load_products_from_csv():
    connection = create_connection()
    if connection is None:
        return
    
    cursor = connection.cursor()
    
    try:
        # Clear existing products
        cursor.execute("DELETE FROM products")
        
        with open('data/products.csv', 'r', encoding='utf-8') as file:
            # Skip comment lines and find the header
            lines = file.readlines()
            header_found = False
            header_line = None
            
            for i, line in enumerate(lines):
                if line.startswith('product_id'):
                    header_found = True
                    header_line = i
                    break
            
            if not header_found:
                print("❌ Could not find product header in CSV file")
                return
            
            # Read from the header line
            file.seek(0)
            for _ in range(header_line):
                file.readline()
            
            csv_reader = csv.DictReader(file)
            count = 0
            
            for row in csv_reader:
                try:
                    cursor.execute("""
                        INSERT INTO products (product_id, name, category, description, price, cost_price, 
                                            quantity, reorder_level, sku)
                        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                    """, (
                        int(row['product_id']),
                        row['name'],
                        row['category'],
                        row['description'],
                        float(row['price']),
                        float(row['cost_price']),
                        int(row['quantity']),
                        int(row['reorder_level']),
                        row['sku']
                    ))
                    count += 1
                except Exception as e:
                    print(f"❌ Error inserting product {row.get('product_id', 'unknown')}: {e}")
                    continue
        
        connection.commit()
        print(f"✅ Products loaded successfully: {count} products")
        
    except Error as e:
        print(f"❌ Error loading products: {e}")
        connection.rollback()
    except Exception as e:
        print(f"❌ Error reading products CSV: {e}")
    finally:
        cursor.close()
        connection.close()

def load_employees_from_csv():
    connection = create_connection()
    if connection is None:
        return
    
    cursor = connection.cursor()
    
    try:
        # Clear existing employees
        cursor.execute("DELETE FROM employees")
        
        with open('data/employees.csv', 'r', encoding='utf-8') as file:
            # Skip comment lines and find the header
            lines = file.readlines()
            header_found = False
            header_line = None
            
            for i, line in enumerate(lines):
                if line.startswith('employee_id'):
                    header_found = True
                    header_line = i
                    break
            
            if not header_found:
                print("❌ Could not find employee header in CSV file")
                return
            
            # Read from the header line
            file.seek(0)
            for _ in range(header_line):
                file.readline()
            
            csv_reader = csv.DictReader(file)
            count = 0
            
            for row in csv_reader:
                try:
                    cursor.execute("""
                        INSERT INTO employees (employee_id, name, email, phone, role, hire_date, salary)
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
                    count += 1
                except Exception as e:
                    print(f"❌ Error inserting employee {row.get('employee_id', 'unknown')}: {e}")
                    continue
        
        connection.commit()
        print(f"✅ Employees loaded successfully: {count} employees")
        
    except Error as e:
        print(f"❌ Error loading employees: {e}")
        connection.rollback()
    except Exception as e:
        print(f"❌ Error reading employees CSV: {e}")
    finally:
        cursor.close()
        connection.close()

def load_sales_from_csv():
    connection = create_connection()
    if connection is None:
        return
    
    cursor = connection.cursor()
    
    try:
        # Clear existing sales
        cursor.execute("DELETE FROM sales")
        
        with open('data/sales.csv', 'r', encoding='utf-8') as file:
            # Skip comment lines and find the header
            lines = file.readlines()
            header_found = False
            header_line = None
            
            for i, line in enumerate(lines):
                if line.startswith('sale_id'):
                    header_found = True
                    header_line = i
                    break
            
            if not header_found:
                print("❌ Could not find sales header in CSV file")
                return
            
            # Read from the header line
            file.seek(0)
            for _ in range(header_line):
                file.readline()
            
            csv_reader = csv.DictReader(file)
            count = 0
            
            for row in csv_reader:
                try:
                    cursor.execute("""
                        INSERT INTO sales (sale_id, product_id, quantity, unit_price, total_amount, 
                                        sale_date, employee_id, customer_name, payment_method)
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
                    count += 1
                except Exception as e:
                    print(f"❌ Error inserting sale {row.get('sale_id', 'unknown')}: {e}")
                    continue
        
        connection.commit()
        print(f"✅ Sales loaded successfully: {count} sales")
        
    except Error as e:
        print(f"❌ Error loading sales: {e}")
        connection.rollback()
    except Exception as e:
        print(f"❌ Error reading sales CSV: {e}")
    finally:
        cursor.close()
        connection.close()

def create_inventory_transactions():
    connection = create_connection()
    if connection is None:
        return
    
    cursor = connection.cursor()
    
    try:
        # Clear existing inventory data
        cursor.execute("DELETE FROM inventory_transactions")
        
        # Create inventory transactions based on current stock levels
        cursor.execute("SELECT product_id, quantity FROM products")
        products = cursor.fetchall()
        
        count = 0
        for product in products:
            try:
                cursor.execute("""
                    INSERT INTO inventory_transactions 
                    (product_id, transaction_type, quantity_change, new_quantity, reason)
                    VALUES (%s, %s, %s, %s, %s)
                """, (
                    product[0],
                    'in',
                    product[1],
                    product[1],
                    'Initial stock load'
                ))
                count += 1
            except Exception as e:
                print(f"❌ Error creating transaction for product {product[0]}: {e}")
                continue
        
        connection.commit()
        print(f"✅ Inventory transactions created: {count} transactions")
        
    except Error as e:
        print(f"❌ Error creating inventory transactions: {e}")
        connection.rollback()
    finally:
        cursor.close()
        connection.close()

def main():
    print("📊 Loading sample data from CSV files...")
    
    # Load data from CSV files in correct order
    load_products_from_csv()  # Must be first due to foreign keys
    load_employees_from_csv() # Must be second
    load_sales_from_csv()     # Must be third (depends on products and employees)
    create_inventory_transactions()
    
    print("\n🎉 Data loading completed!")
    
    # Display counts
    connection = create_connection()
    if connection:
        cursor = connection.cursor()
        
        cursor.execute("SELECT COUNT(*) FROM products")
        product_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM employees")
        employee_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM sales")
        sales_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM inventory_transactions")
        inventory_count = cursor.fetchone()[0]
        
        print(f"\n📈 Summary:")
        print(f"   Products: {product_count}")
        print(f"   Employees: {employee_count}")
        print(f"   Sales: {sales_count}")
        print(f"   Inventory Transactions: {inventory_count}")
        
        cursor.close()
        connection.close()

if __name__ == '__main__':
    main()