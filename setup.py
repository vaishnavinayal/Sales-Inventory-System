# sales_inventory_system/setup.py
import os
import sys
import mysql.connector
from mysql.connector import Error
import subprocess

def print_step(step, message):
    print(f"\n{'='*50}")
    print(f"🔧 {step}: {message}")
    print(f"{'='*50}")

def run_command(command, description):
    print(f"\n📦 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print("✅ Success")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error: {e}")
        return False

def create_database():
    print_step("STEP 1", "Database Setup")
    
    try:
        # Connect to MySQL server - FIXED PASSWORD
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password='newpass123'  # CHANGED FROM EMPTY STRING
        )
        
        if connection.is_connected():
            cursor = connection.cursor()
            
            # Create database
            cursor.execute("CREATE DATABASE IF NOT EXISTS sales_inventory_db")
            print("✅ Database 'sales_inventory_db' created successfully")
            
            # Use the database
            cursor.execute("USE sales_inventory_db")
            
            # Read and execute schema
            with open('schema.sql', 'r') as file:
                schema_sql = file.read()
                
            # Split by semicolon and execute each statement
            statements = schema_sql.split(';')
            for statement in statements:
                if statement.strip():
                    try:
                        cursor.execute(statement)
                        print(f"✅ Executed SQL statement")
                    except Error as e:
                        if "already exists" not in str(e):
                            print(f"⚠️ Skipped: {e}")
            
            connection.commit()
            print("✅ Schema imported successfully")
            
    except Error as e:
        print(f"❌ Database error: {e}")
        return False
    finally:
        if 'connection' in locals() and connection.is_connected():
            cursor.close()
            connection.close()
    
    return True

def install_dependencies():
    print_step("STEP 2", "Installing Dependencies")
    
    # Create virtual environment
    if not run_command("python -m venv venv", "Creating virtual environment"):
        return False
    
    # Install requirements
    pip_cmd = "venv\\Scripts\\pip" if os.name == 'nt' else "venv/bin/pip"
    if not run_command(f"{pip_cmd} install -r requirements.txt", "Installing Python packages"):
        return False
    
    return True

def load_sample_data():
    print_step("STEP 3", "Loading Sample Data")
    
    try:
        # Run the data loading script
        python_cmd = "venv\\Scripts\\python" if os.name == 'nt' else "venv/bin/python"
        result = subprocess.run(
            f"{python_cmd} scripts/load_data.py", 
            shell=True, 
            check=True, 
            capture_output=True, 
            text=True
        )
        print("✅ Sample data loaded successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error loading data: {e}")
        return False

def create_env_file():
    print_step("STEP 4", "Creating Environment Configuration")
    
    env_content = """DB_HOST=localhost
DB_NAME=sales_inventory_db
DB_USER=root
DB_PASSWORD=newpass123
SECRET_KEY=your-secret-key-change-in-production
"""
    
    try:
        with open('.env', 'w') as f:
            f.write(env_content)
        print("✅ Environment file created (.env)")
        return True
    except Exception as e:
        print(f"❌ Error creating .env file: {e}")
        return False

def main():
    print("🚀 Sales & Inventory Management System - Automated Setup")
    print("This script will set up the complete project environment.")
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        return
    
    # Step 1: Database setup
    if not create_database():
        print("❌ Database setup failed. Please check MySQL is running.")
        return
    
    # Step 2: Install dependencies
    if not install_dependencies():
        print("❌ Dependency installation failed.")
        return
    
    # Step 3: Load sample data
    if not load_sample_data():
        print("⚠️ Sample data loading failed, but setup can continue.")
    
    # Step 4: Create environment file
    create_env_file()
    
    print_step("SETUP COMPLETE", "🎉 Project is ready to use!")
    
    print("\n📋 Next Steps:")
    print("1. Start the Flask server:")
    print("   Windows: venv\\Scripts\\python run.py")
    print("   Mac/Linux: venv/bin/python run.py")
    print("2. Open http://localhost:5000 in your browser")
    print("3. Login with demo credentials:")
    print("   - Admin: admin / admin123")
    print("   - Manager: manager / manager123")
    print("   - Staff: staff / staff123")
    
    print("\n🔧 Debug endpoints:")
    print("   http://localhost:5000/api/debug/database")
    print("   http://localhost:5000/api/debug/products")
    print("   http://localhost:5000/api/debug/sales")

if __name__ == "__main__":
    main()