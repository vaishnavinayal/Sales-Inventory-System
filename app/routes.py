from flask import Flask, jsonify, request, render_template, session, redirect, url_for, flash, send_from_directory
from flask_login import login_user, logout_user, login_required, current_user
import json
import os
from app import app
from app.models import User, Product, Sale, Employee, InventoryTransaction
from app.utils import Analytics
from app.db import db
import os

# Serve static files
@app.route('/styles.css')
def serve_css():
    return send_from_directory(app.static_folder, 'styles.css')

@app.route('/script.js')
def serve_js():
    return send_from_directory(app.static_folder, 'script.js')

# Authentication routes
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'GET':
        return render_template('index.html')
    
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    
    # Simple demo authentication (no hashing)
    demo_users = {
        'admin': {'password': 'admin123', 'role': 'admin', 'user_id': 1},
        'manager': {'password': 'manager123', 'role': 'manager', 'user_id': 2},
        'staff': {'password': 'staff123', 'role': 'staff', 'user_id': 3},
        'john': {'password': 'password123', 'role': 'manager', 'user_id': 4},
        'sarah': {'password': 'password123', 'role': 'staff', 'user_id': 5}
    }
    
    if username in demo_users and password == demo_users[username]['password']:
        # Create user object
        user = User(demo_users[username]['user_id'], username, demo_users[username]['role'])
        login_user(user)
        return jsonify({
            'success': True,
            'message': 'Login successful',
            'user': {'username': username, 'role': demo_users[username]['role']}
        })
    
    return jsonify({'success': False, 'message': 'Invalid credentials'})

@app.route('/logout', methods=['POST'])
def logout():
    """Enhanced logout endpoint that clears both server and client sessions"""
    try:
        logout_user()
        return jsonify({
            'success': True, 
            'message': 'Logged out successfully'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Logout error: {str(e)}'
        }), 500

@app.route('/api/check-auth')
def check_auth():
    if current_user.is_authenticated:
        return jsonify({
            'authenticated': True,
            'user': {'username': current_user.username, 'role': current_user.role}
        })
    return jsonify({'authenticated': False})

# Debug routes
@app.route('/api/debug/products')
def debug_products():
    """Debug endpoint to check products data"""
    try:
        products = Product.get_all()
        return jsonify({
            'success': True,
            'count': len(products),
            'products': products[:5]  # Return first 5 for debugging
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/debug/sales')
def debug_sales():
    """Debug endpoint to check sales data"""
    try:
        sales = Sale.get_all()
        return jsonify({
            'success': True,
            'count': len(sales),
            'sales': sales[:5]  # Return first 5 for debugging
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/debug/database')
def debug_database():
    """Debug endpoint to check database connection and tables"""
    try:
        from app.db import db
        connection = db.get_connection()
        if connection:
            cursor = connection.cursor(dictionary=True)
            
            # Check tables
            cursor.execute("SHOW TABLES")
            tables = cursor.fetchall()
            
            # Check products count
            cursor.execute("SELECT COUNT(*) as count FROM products")
            products_count = cursor.fetchone()
            
            # Check sales count
            cursor.execute("SELECT COUNT(*) as count FROM sales")
            sales_count = cursor.fetchone()
            
            cursor.close()
            connection.close()
            
            return jsonify({
                'success': True,
                'tables': [table for table in tables],
                'products_count': products_count['count'],
                'sales_count': sales_count['count']
            })
        else:
            return jsonify({'success': False, 'error': 'No database connection'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

# Dashboard routes
@app.route('/api/dashboard/stats')
@login_required
def dashboard_stats():
    stats = Analytics.get_dashboard_stats()
    return jsonify(stats)

@app.route('/api/dashboard/sales-trend')
@login_required
def sales_trend():
    days = request.args.get('days', 30, type=int)
    trend_data = Analytics.get_sales_trend(days)
    return jsonify(trend_data)

@app.route('/api/dashboard/top-products')
@login_required
def top_products():
    limit = request.args.get('limit', 5, type=int)
    top_products_data = Analytics.get_top_products(limit)
    return jsonify(top_products_data)

@app.route('/api/dashboard/categories')
@login_required
def category_analysis():
    category_data = Analytics.get_category_analysis()
    return jsonify(category_data)

@app.route('/api/dashboard/low-stock')
@login_required
def get_low_stock():
    low_stock_products = Product.get_low_stock()
    return jsonify(low_stock_products)

@app.route('/api/dashboard/recent-sales')
@login_required
def get_recent_sales():
    limit = request.args.get('limit', 5, type=int)
    recent_sales = Sale.get_recent(limit)
    return jsonify(recent_sales)

# Product routes
@app.route('/api/products', methods=['GET'])
@login_required
def get_products():
    products = Product.get_all()
    return jsonify(products)

@app.route('/api/products', methods=['POST'])
@login_required
def create_product():
    if current_user.role not in ['admin', 'manager']:
        return jsonify({'success': False, 'message': 'Insufficient permissions'}), 403
    
    data = request.get_json()
    product_id = Product.create(
        name=data['name'],
        category=data['category'],
        description=data.get('description', ''),
        price=float(data['price']),
        cost_price=float(data.get('cost_price', data['price'])),
        quantity=int(data['quantity']),
        reorder_level=int(data.get('reorder_level', 10)),
        sku=data.get('sku', '')
    )
    
    if product_id:
        return jsonify({'success': True, 'message': 'Product created successfully', 'product_id': product_id})
    else:
        return jsonify({'success': False, 'message': 'Failed to create product'}), 500

@app.route('/api/products/<int:product_id>', methods=['PUT'])
@login_required
def update_product(product_id):
    if current_user.role not in ['admin', 'manager']:
        return jsonify({'success': False, 'message': 'Insufficient permissions'}), 403
    
    data = request.get_json()
    result = Product.update(
        product_id=product_id,
        name=data['name'],
        category=data['category'],
        description=data.get('description', ''),
        price=float(data['price']),
        cost_price=float(data.get('cost_price', data['price'])),
        reorder_level=int(data.get('reorder_level', 10)),
        sku=data.get('sku', '')
    )
    
    if result:
        return jsonify({'success': True, 'message': 'Product updated successfully'})
    else:
        return jsonify({'success': False, 'message': 'Failed to update product'}), 500

@app.route('/api/products/<int:product_id>', methods=['DELETE'])
@login_required
def delete_product(product_id):
    if current_user.role != 'admin':
        return jsonify({'success': False, 'message': 'Insufficient permissions'}), 403
    
    result = Product.delete(product_id)
    if result:
        return jsonify({'success': True, 'message': 'Product deleted successfully'})
    else:
        return jsonify({'success': False, 'message': 'Failed to delete product'}), 500

# Sales routes
@app.route('/api/sales', methods=['GET'])
@login_required
def get_sales():
    sales = Sale.get_all()
    return jsonify(sales)

@app.route('/api/sales', methods=['POST'])
@login_required
def create_sale():
    data = request.get_json()
    sale_id = Sale.create(
        product_id=int(data['product_id']),
        quantity=int(data['quantity']),
        unit_price=float(data['unit_price']),
        employee_id=int(data['employee_id']),
        customer_name=data.get('customer_name', 'Walk-in Customer'),
        payment_method=data.get('payment_method', 'cash')
    )
    
    if sale_id:
        return jsonify({'success': True, 'message': 'Sale recorded successfully', 'sale_id': sale_id})
    else:
        return jsonify({'success': False, 'message': 'Failed to record sale'}), 500

@app.route('/api/sales/<int:sale_id>', methods=['DELETE'])
@login_required
def delete_sale(sale_id):
    try:
        result = Sale.delete(sale_id)
        if result:
            return jsonify({'success': True, 'message': 'Sale deleted successfully'})
        else:
            return jsonify({'success': False, 'message': 'Failed to delete sale'}), 500
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/products/<int:product_id>/restock', methods=['POST'])
@login_required
def restock_product(product_id):
    if current_user.role not in ['admin', 'manager']:
        return jsonify({'success': False, 'message': 'Insufficient permissions'}), 403
    
    data = request.get_json()
    additional_quantity = data.get('quantity', 0)
    
    product = Product.get_by_id(product_id)
    if not product:
        return jsonify({'success': False, 'message': 'Product not found'}), 404
    
    new_quantity = product['quantity'] + additional_quantity
    
    result = Product.update_quantity(product_id, new_quantity)
    if result:
        # Record inventory transaction
        InventoryTransaction.create(
            product_id=product_id,
            transaction_type='in',
            quantity_change=additional_quantity,
            new_quantity=new_quantity,
            reason='Restock from dashboard',
            performed_by=current_user.id
        )
        return jsonify({'success': True, 'message': 'Product restocked successfully'})
    else:
        return jsonify({'success': False, 'message': 'Failed to restock product'}), 500

# Employee routes
@app.route('/api/employees', methods=['GET'])
@login_required
def get_employees():
    employees = Employee.get_all()
    return jsonify(employees)

# Inventory routes
@app.route('/api/inventory/transactions', methods=['GET'])
@login_required
def get_inventory_transactions():
    transactions = InventoryTransaction.get_all()
    return jsonify(transactions)

@app.route('/api/inventory/update-stock', methods=['POST'])
@login_required
def update_stock():
    if current_user.role not in ['admin', 'manager']:
        return jsonify({'success': False, 'message': 'Insufficient permissions'}), 403
    
    try:
        data = request.get_json()
        product_id = data['product_id']
        new_quantity = int(data['quantity'])
        reason = data.get('reason', 'Manual adjustment')
        
        # Get current quantity
        product = Product.get_by_id(product_id)
        if not product:
            return jsonify({'success': False, 'message': 'Product not found'}), 404
        
        quantity_change = new_quantity - product['quantity']
        
        # Update product quantity
        result = Product.update_quantity(product_id, new_quantity)
        if result:
            # Record transaction
            transaction_result = InventoryTransaction.create(
                product_id=product_id,
                transaction_type='adjustment',
                quantity_change=quantity_change,
                new_quantity=new_quantity,
                reason=reason,
                performed_by=current_user.id
            )
            
            if transaction_result:
                return jsonify({'success': True, 'message': 'Stock updated successfully'})
            else:
                return jsonify({'success': True, 'message': 'Stock updated but failed to record transaction'})
        else:
            return jsonify({'success': False, 'message': 'Failed to update stock'}), 500
            
    except Exception as e:
        print(f"Error in update_stock: {e}")
        return jsonify({'success': False, 'message': f'Error: {str(e)}'}), 500

# Forecast routes
@app.route('/api/forecast')
@login_required
def get_forecast():
    try:
        days = request.args.get('days', 30, type=int)
        
        # Import here to avoid circular imports
        from app.ml_utils import SalesForecast
        forecast_data = SalesForecast.predict_sales(days)
        return jsonify(forecast_data)
    except Exception as e:
        print(f"Error in forecast endpoint: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/forecast/insights')
@login_required
def get_forecast_insights():
    try:
        # Import here to avoid circular imports
        from app.ml_utils import SalesForecast
        insights = SalesForecast.get_forecast_insights()
        return jsonify(insights)
    except Exception as e:
        print(f"Error in forecast insights endpoint: {e}")
        return jsonify({'error': str(e)}), 500

# Receipt routes
@app.route('/receipt')
@login_required
def receipt():
    return render_template('receipt.html')

# Email functionality for receipts
@app.route('/api/receipt/send-email', methods=['POST'])
@login_required
def send_receipt_email():
    try:
        data = request.get_json()
        receipt_data = data.get('receipt_data')
        customer_email = data.get('customer_email')
        customer_name = data.get('customer_name', 'Valued Customer')
        
        # For demo purposes - in production, integrate with real email service
        print(f"📧 Receipt email would be sent to: {customer_email}")
        print(f"👤 Customer: {customer_name}")
        print(f"📄 Receipt data length: {len(receipt_data) if receipt_data else 0}")
        
        # Simulate email sending
        email_sent = True  # In real implementation, this would be the result of actual email sending
        
        if email_sent:
            return jsonify({
                'success': True, 
                'message': 'Receipt email sent successfully!',
                'email': customer_email
            })
        else:
            return jsonify({
                'success': False, 
                'message': 'Failed to send email. Please try again.'
            }), 500
            
    except Exception as e:
        print(f"Error sending email: {e}")
        return jsonify({
            'success': False,
            'message': f'Error sending email: {str(e)}'
        }), 500

# Serve frontend pages
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html')

@app.route('/products')
@login_required
def products():
    return render_template('products.html')

@app.route('/sales')
@login_required
def sales():
    return render_template('sales.html')

@app.route('/inventory')
@login_required
def inventory():
    return render_template('inventory.html')

@app.route('/reports')
@login_required
def reports():
    return render_template('reports.html')

@app.route('/forecast')
@login_required
def forecast():
    return render_template('forecast.html')

# Catch-all route for frontend routing
@app.route('/<path:path>')
def catch_all(path):
    if path.endswith('.css') or path.endswith('.js'):
        return send_from_directory(app.static_folder, path)
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000)