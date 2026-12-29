from flask_login import UserMixin
from app.db import db
from datetime import datetime

class User(UserMixin):
    def __init__(self, user_id, username, role):
        self.id = user_id
        self.username = username
        self.role = role

    @staticmethod
    def get(user_id):
        query = "SELECT * FROM users WHERE user_id = %s"
        result = db.execute_query(query, (user_id,), fetch=True)
        if result:
            user_data = result[0]
            return User(user_data['user_id'], user_data['username'], user_data['role'])
        return None

    @staticmethod
    def get_by_username(username):
        query = "SELECT * FROM users WHERE username = %s"
        result = db.execute_query(query, (username,), fetch=True)
        if result:
            user_data = result[0]
            return User(user_data['user_id'], user_data['username'], user_data['role'])
        return None

class Product:
    @staticmethod
    def get_all():
        try:
            query = "SELECT * FROM products ORDER BY name"
            result = db.execute_query(query, fetch=True)
            print(f"✅ Retrieved {len(result) if result else 0} products from database")
            return result or []
        except Exception as e:
            print(f"❌ ERROR in Product.get_all(): {e}")
            return []

    @staticmethod
    def get_by_id(product_id):
        query = "SELECT * FROM products WHERE product_id = %s"
        result = db.execute_query(query, (product_id,), fetch=True)
        return result[0] if result else None

    @staticmethod
    def create(name, category, description, price, cost_price, quantity, reorder_level, sku):
        try:
            query = """INSERT INTO products (name, category, description, price, cost_price, 
                      quantity, reorder_level, sku) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"""
            result = db.execute_query(query, (name, category, description, price, cost_price, 
                                            quantity, reorder_level, sku))
            print(f"🔄 Product creation result: {result}")
            
            # If result is a number (lastrowid), creation was successful
            if isinstance(result, int) and result > 0:
                print(f"✅ Product created successfully with ID: {result}")
                return result
            else:
                print("❌ Product creation failed - no ID returned")
                return None
                
        except Exception as e:
            print(f"❌ ERROR in Product.create(): {e}")
            return None

    @staticmethod
    def update(product_id, name, category, description, price, cost_price, quantity, reorder_level, sku):
        try:
            query = """UPDATE products SET name=%s, category=%s, description=%s, price=%s, 
                      cost_price=%s, quantity=%s, reorder_level=%s, sku=%s, updated_at=NOW() 
                      WHERE product_id=%s"""
            result = db.execute_query(query, (name, category, description, price, cost_price, 
                                            quantity, reorder_level, sku, product_id))
            print(f"🔄 Product update result: {result}")
            
            # For UPDATE, result should be True if rows were affected
            if result is True:
                print(f"✅ Product updated successfully for ID: {product_id}")
                return True
            else:
                print(f"❌ Product update failed for ID: {product_id}")
                return False
                
        except Exception as e:
            print(f"❌ ERROR in Product.update(): {e}")
            return False

    @staticmethod
    def delete(product_id):
        try:
            query = "DELETE FROM products WHERE product_id = %s"
            result = db.execute_query(query, (product_id,))
            print(f"🔄 Product deletion result: {result}")
            
            if result is True:
                print(f"✅ Product deleted successfully for ID: {product_id}")
                return True
            else:
                print(f"❌ Product deletion failed for ID: {product_id}")
                return False
                
        except Exception as e:
            print(f"❌ ERROR in Product.delete(): {e}")
            return False

    @staticmethod
    def update_quantity(product_id, new_quantity):
        try:
            query = "UPDATE products SET quantity = %s, updated_at=NOW() WHERE product_id = %s"
            result = db.execute_query(query, (new_quantity, product_id))
            return result is True
        except Exception as e:
            print(f"❌ Error updating product quantity: {e}")
            return False

    @staticmethod
    def get_low_stock():
        query = "SELECT * FROM products WHERE quantity <= reorder_level ORDER BY quantity ASC"
        result = db.execute_query(query, fetch=True)
        return result if result else []

class Sale:
    @staticmethod
    def get_all():
        try:
            query = """SELECT s.*, p.name as product_name, e.name as employee_name 
                      FROM sales s 
                      LEFT JOIN products p ON s.product_id = p.product_id 
                      LEFT JOIN employees e ON s.employee_id = e.employee_id 
                      ORDER BY s.sale_date DESC"""
            result = db.execute_query(query, fetch=True)
            print(f"✅ Retrieved {len(result) if result else 0} sales from database")
            return result or []
        except Exception as e:
            print(f"❌ ERROR in Sale.get_all(): {e}")
            return []

    @staticmethod
    def get_recent(limit=10):
        query = """SELECT s.*, p.name as product_name, e.name as employee_name 
                  FROM sales s 
                  LEFT JOIN products p ON s.product_id = p.product_id 
                  LEFT JOIN employees e ON s.employee_id = e.employee_id 
                  ORDER BY s.sale_date DESC LIMIT %s"""
        result = db.execute_query(query, (limit,), fetch=True)
        return result if result else []

    @staticmethod
    def create(product_id, quantity, unit_price, employee_id, customer_name, payment_method):
        try:
            total_amount = quantity * unit_price
            query = """INSERT INTO sales (product_id, quantity, unit_price, total_amount, 
                      sale_date, employee_id, customer_name, payment_method) 
                      VALUES (%s, %s, %s, %s, NOW(), %s, %s, %s)"""
            
            result = db.execute_query(query, (product_id, quantity, unit_price, total_amount, 
                                            employee_id, customer_name, payment_method))
            
            print(f"🔄 Sale creation result: {result}")
            
            # If result is a number (lastrowid), creation was successful
            if isinstance(result, int) and result > 0:
                print(f"✅ Sale created successfully with ID: {result}")
                
                # Update product quantity
                product = Product.get_by_id(product_id)
                if product:
                    new_quantity = product['quantity'] - quantity
                    success = Product.update_quantity(product_id, new_quantity)
                    if success:
                        print(f"✅ Updated product quantity for ID {product_id}")
                    else:
                        print(f"❌ Failed to update product quantity for ID {product_id}")
                
                return result
            else:
                print("❌ Sale creation failed - no ID returned")
                return None
                
        except Exception as e:
            print(f"❌ ERROR in Sale.create(): {e}")
            return None

    @staticmethod
    def delete(sale_id):
        try:
            # First get the sale details to restore inventory
            sale = db.execute_query("SELECT * FROM sales WHERE sale_id = %s", (sale_id,), fetch=True)
            if not sale:
                return False
            
            sale = sale[0]
            
            # Restore product quantity
            product = Product.get_by_id(sale['product_id'])
            if product:
                new_quantity = product['quantity'] + sale['quantity']
                Product.update_quantity(sale['product_id'], new_quantity)
            
            # Delete the sale
            result = db.execute_query("DELETE FROM sales WHERE sale_id = %s", (sale_id,))
            return result is True
            
        except Exception as e:
            print(f"❌ Error deleting sale: {e}")
            return False

class Employee:
    @staticmethod
    def get_all():
        try:
            query = "SELECT * FROM employees ORDER BY name"
            result = db.execute_query(query, fetch=True)
            print(f"✅ Retrieved {len(result) if result else 0} employees from database")
            return result or []
        except Exception as e:
            print(f"❌ ERROR in Employee.get_all(): {e}")
            return []

class InventoryTransaction:
    @staticmethod
    def create(product_id, transaction_type, quantity_change, new_quantity, reason, performed_by=None):
        try:
            query = """INSERT INTO inventory_transactions 
                      (product_id, transaction_type, quantity_change, new_quantity, reason, performed_by) 
                      VALUES (%s, %s, %s, %s, %s, %s)"""
            result = db.execute_query(query, (product_id, transaction_type, quantity_change, 
                                            new_quantity, reason, performed_by))
            return isinstance(result, int) and result > 0
        except Exception as e:
            print(f"❌ Error creating inventory transaction: {e}")
            return False

    @staticmethod
    def get_all():
        query = """SELECT it.*, p.name as product_name 
                  FROM inventory_transactions it 
                  LEFT JOIN products p ON it.product_id = p.product_id 
                  ORDER BY it.transaction_date DESC"""
        result = db.execute_query(query, fetch=True)
        return result if result else []