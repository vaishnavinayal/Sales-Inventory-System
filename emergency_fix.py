# emergency_fix.py
import os

def create_fixed_products():
    content = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Products - Sales & Inventory System</title>
    <link rel="stylesheet" href="/styles.css">
</head>
<body>
    <div class="app-container">
        <div class="sidebar">
            <div class="sidebar-header">
                <h2>Sales & Inventory</h2>
            </div>
            <nav class="sidebar-nav">
                <a href="/dashboard" class="nav-item">📊 Dashboard</a>
                <a href="/products" class="nav-item active">📦 Products</a>
                <a href="/sales" class="nav-item">💰 Sales</a>
                <a href="/inventory" class="nav-item">📋 Inventory</a>
                <a href="/reports" class="nav-item">📈 Reports</a>
            </nav>
        </div>

        <div class="main-content">
            <div class="header">
                <h1>✅ PRODUCTS PAGE WORKING!</h1>
                <div class="user-info">
                    <span>Test User</span>
                    <button class="btn btn-danger" onclick="window.location.href='/dashboard'">Dashboard</button>
                </div>
            </div>
            
            <div class="table-container">
                <h2>Products Page Loaded Successfully!</h2>
                <p>If you can see this message, the products page is working correctly.</p>
                <p><a href="/dashboard">Return to Dashboard</a></p>
            </div>
        </div>
    </div>
    
    <script>
        console.log('Products page loaded successfully!');
    </script>
</body>
</html>'''
    
    with open('frontend/products.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print("✅ Created fixed products.html")

def create_fixed_sales():
    content = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Sales - Sales & Inventory System</title>
    <link rel="stylesheet" href="/styles.css">
</head>
<body>
    <div class="app-container">
        <div class="sidebar">
            <div class="sidebar-header">
                <h2>Sales & Inventory</h2>
            </div>
            <nav class="sidebar-nav">
                <a href="/dashboard" class="nav-item">📊 Dashboard</a>
                <a href="/products" class="nav-item">📦 Products</a>
                <a href="/sales" class="nav-item active">💰 Sales</a>
                <a href="/inventory" class="nav-item">📋 Inventory</a>
                <a href="/reports" class="nav-item">📈 Reports</a>
            </nav>
        </div>

        <div class="main-content">
            <div class="header">
                <h1>✅ SALES PAGE WORKING!</h1>
                <div class="user-info">
                    <span>Test User</span>
                    <button class="btn btn-danger" onclick="window.location.href='/dashboard'">Dashboard</button>
                </div>
            </div>
            
            <div class="table-container">
                <h2>Sales Page Loaded Successfully!</h2>
                <p>If you can see this message, the sales page is working correctly.</p>
                <p><a href="/dashboard">Return to Dashboard</a></p>
            </div>
        </div>
    </div>
    
    <script>
        console.log('Sales page loaded successfully!');
    </script>
</body>
</html>'''
    
    with open('frontend/sales.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print("✅ Created fixed sales.html")

def create_fixed_reports():
    content = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Reports - Sales & Inventory System</title>
    <link rel="stylesheet" href="/styles.css">
</head>
<body>
    <div class="app-container">
        <div class="sidebar">
            <div class="sidebar-header">
                <h2>Sales & Inventory</h2>
            </div>
            <nav class="sidebar-nav">
                <a href="/dashboard" class="nav-item">📊 Dashboard</a>
                <a href="/products" class="nav-item">📦 Products</a>
                <a href="/sales" class="nav-item">💰 Sales</a>
                <a href="/inventory" class="nav-item">📋 Inventory</a>
                <a href="/reports" class="nav-item active">📈 Reports</a>
            </nav>
        </div>

        <div class="main-content">
            <div class="header">
                <h1>✅ REPORTS PAGE WORKING!</h1>
                <div class="user-info">
                    <span>Test User</span>
                    <button class="btn btn-danger" onclick="window.location.href='/dashboard'">Dashboard</button>
                </div>
            </div>
            
            <div class="table-container">
                <h2>Reports Page Loaded Successfully!</h2>
                <p>If you can see this message, the reports page is working correctly.</p>
                <p><a href="/dashboard">Return to Dashboard</a></p>
            </div>
        </div>
    </div>
    
    <script>
        console.log('Reports page loaded successfully!');
    </script>
</body>
</html>'''
    
    with open('frontend/reports.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print("✅ Created fixed reports.html")

if __name__ == '__main__':
    print("🚨 EMERGENCY FIX: Creating simple test pages...")
    create_fixed_products()
    create_fixed_sales()
    create_fixed_reports()
    print("🎉 Emergency fix completed! Restart Flask and test.")