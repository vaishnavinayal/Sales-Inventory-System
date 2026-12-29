import mysql.connector
from mysql.connector import Error
import csv
import os

def reset_database():
    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password='newpass123'
        )
        
        cursor = connection.cursor()
        
        print("🔄 Resetting database...")
        cursor.execute("DROP DATABASE IF EXISTS sales_inventory_db")
        cursor.execute("CREATE DATABASE sales_inventory_db")
        cursor.execute("USE sales_inventory_db")
        
        print("📊 Creating tables...")
        
        # Users table
        cursor.execute("""
            CREATE TABLE users (
                user_id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(50) UNIQUE NOT NULL,
                password VARCHAR(255) NOT NULL,
                role ENUM('admin', 'manager', 'staff') NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Employees table
        cursor.execute("""
            CREATE TABLE employees (
                employee_id INT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                email VARCHAR(100),
                phone VARCHAR(20),
                role VARCHAR(50),
                hire_date DATE,
                salary DECIMAL(10,2),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Products table
        cursor.execute("""
            CREATE TABLE products (
                product_id INT PRIMARY KEY,
                name VARCHAR(255) NOT NULL,
                category VARCHAR(100) NOT NULL,
                description TEXT,
                price DECIMAL(10,2) NOT NULL,
                cost_price DECIMAL(10,2) NOT NULL,
                quantity INT NOT NULL DEFAULT 0,
                reorder_level INT NOT NULL DEFAULT 10,
                sku VARCHAR(100) UNIQUE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
            )
        """)
        
        # Sales table
        cursor.execute("""
            CREATE TABLE sales (
                sale_id INT PRIMARY KEY,
                product_id INT NOT NULL,
                quantity INT NOT NULL,
                unit_price DECIMAL(10,2) NOT NULL,
                total_amount DECIMAL(10,2) NOT NULL,
                sale_date DATETIME NOT NULL,
                employee_id INT NOT NULL,
                customer_name VARCHAR(255),
                payment_method ENUM('cash', 'card', 'digital') DEFAULT 'cash',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (product_id) REFERENCES products(product_id) ON DELETE CASCADE,
                FOREIGN KEY (employee_id) REFERENCES employees(employee_id) ON DELETE CASCADE
            )
        """)
        
        # Inventory transactions table
        cursor.execute("""
            CREATE TABLE inventory_transactions (
                transaction_id INT AUTO_INCREMENT PRIMARY KEY,
                product_id INT NOT NULL,
                transaction_type ENUM('in', 'out', 'adjustment') NOT NULL,
                quantity_change INT NOT NULL,
                new_quantity INT NOT NULL,
                reason VARCHAR(255),
                transaction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                performed_by INT,
                FOREIGN KEY (product_id) REFERENCES products(product_id) ON DELETE CASCADE,
                FOREIGN KEY (performed_by) REFERENCES users(user_id) ON DELETE SET NULL
            )
        """)
        
        # Insert default users
        print("👥 Adding default users...")
        cursor.execute("""
            INSERT INTO users (username, password, role) VALUES
            ('admin', 'admin123', 'admin'),
            ('manager', 'manager123', 'manager'),
            ('staff', 'staff123', 'staff'),
            ('john', 'password123', 'manager'),
            ('sarah', 'password123', 'staff')
        """)
        
        connection.commit()
        print("✅ Database schema created successfully!")
        
        # Now load CSV data
        print("🔄 Loading data from CSV files...")
        
        # Load products
        print("📦 Loading products...")
        with open('data/products.csv', 'r', encoding='utf-8') as file:
            csv_reader = csv.DictReader(file)
            for row in csv_reader:
                cursor.execute("""
                    INSERT INTO products 
                    (product_id, name, category, description, price, cost_price, quantity, reorder_level, sku)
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
        
        print("✅ Products loaded")
        
        # Load employees
        print("👥 Loading employees...")
        with open('data/employees.csv', 'r', encoding='utf-8') as file:
            csv_reader = csv.DictReader(file)
            for row in csv_reader:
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
        
        print("✅ Employees loaded")
        
        # Load sales
        print("💰 Loading sales...")
        with open('data/sales.csv', 'r', encoding='utf-8') as file:
            csv_reader = csv.DictReader(file)
            for row in csv_reader:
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
        
        print("✅ Sales loaded")
        
        connection.commit()
        print("🎉 All data loaded successfully!")
        
        # Show final counts
        cursor.execute("SELECT COUNT(*) FROM products")
        products_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM employees")
        employees_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM sales")
        sales_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM users")
        users_count = cursor.fetchone()[0]
        
        print(f"\n📊 Final Database Counts:")
        print(f"   Users: {users_count}")
        print(f"   Products: {products_count}")
        print(f"   Employees: {employees_count}")
        print(f"   Sales: {sales_count}")
        
    except Error as e:
        print(f"❌ Error: {e}")
        connection.rollback()
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

if __name__ == "__main__":
    reset_database()