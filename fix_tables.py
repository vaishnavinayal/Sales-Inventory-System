import mysql.connector
from mysql.connector import Error
import csv

def fix_tables():
    print("🔄 Fixing table structure...")
    
    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password='newpass123',
            database='sales_inventory_db'
        )
        
        cursor = connection.cursor()
        
        # First disable foreign key checks
        print("🔧 Disabling foreign key checks...")
        cursor.execute("SET FOREIGN_KEY_CHECKS = 0")
        
        # Drop tables in correct order (respecting dependencies)
        print("🗑️  Dropping tables...")
        cursor.execute("DROP TABLE IF EXISTS inventory_transactions")
        cursor.execute("DROP TABLE IF EXISTS sales")
        cursor.execute("DROP TABLE IF EXISTS products")
        
        # Re-enable foreign key checks
        cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
        
        # Recreate products table with AUTO_INCREMENT
        print("📦 Creating products table with AUTO_INCREMENT...")
        cursor.execute("""
            CREATE TABLE products (
                product_id INT AUTO_INCREMENT PRIMARY KEY,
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
        
        # Recreate sales table with AUTO_INCREMENT
        print("💰 Creating sales table with AUTO_INCREMENT...")
        cursor.execute("""
            CREATE TABLE sales (
                sale_id INT AUTO_INCREMENT PRIMARY KEY,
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
        
        # Recreate inventory_transactions table
        print("📋 Creating inventory_transactions table...")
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
        
        # Load products from CSV
        print("📥 Loading products data...")
        products_loaded = 0
        with open('data/products.csv', 'r', encoding='utf-8') as file:
            csv_reader = csv.DictReader(file)
            for row in csv_reader:
                cursor.execute("""
                    INSERT INTO products (name, category, description, price, cost_price, quantity, reorder_level, sku)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                """, (
                    row['name'],
                    row['category'],
                    row['description'],
                    float(row['price']),
                    float(row['cost_price']),
                    int(row['quantity']),
                    int(row['reorder_level']),
                    row['sku']
                ))
                products_loaded += 1
        
        # Load sales from CSV
        print("📥 Loading sales data...")
        sales_loaded = 0
        with open('data/sales.csv', 'r', encoding='utf-8') as file:
            csv_reader = csv.DictReader(file)
            for row in csv_reader:
                cursor.execute("""
                    INSERT INTO sales (product_id, quantity, unit_price, total_amount, sale_date, employee_id, customer_name, payment_method)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                """, (
                    int(row['product_id']),
                    int(row['quantity']),
                    float(row['unit_price']),
                    float(row['total_amount']),
                    row['sale_date'],
                    int(row['employee_id']),
                    row['customer_name'],
                    row['payment_method']
                ))
                sales_loaded += 1
        
        connection.commit()
        
        print(f"✅ Tables fixed successfully!")
        print(f"   Products loaded: {products_loaded}")
        print(f"   Sales loaded: {sales_loaded}")
        
        # Verify AUTO_INCREMENT is working
        cursor.execute("SHOW TABLE STATUS LIKE 'products'")
        products_status = cursor.fetchone()
        print(f"   Products Auto_increment: {products_status[10]}")
        
        cursor.execute("SHOW TABLE STATUS LIKE 'sales'")
        sales_status = cursor.fetchone()
        print(f"   Sales Auto_increment: {sales_status[10]}")
        
        cursor.close()
        connection.close()
        
        print("\n🎉 Database structure fixed! Now products and sales should create successfully.")
        
    except Error as e:
        print(f"❌ Error fixing tables: {e}")

if __name__ == "__main__":
    fix_tables()