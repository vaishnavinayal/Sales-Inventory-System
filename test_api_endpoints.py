import requests
import json

def test_api():
    base_url = "http://localhost:5000"
    
    # Test login first
    login_data = {
        "username": "admin", 
        "password": "admin123"
    }
    
    try:
        # Login
        print("🔐 Testing login...")
        login_response = requests.post(f"{base_url}/login", json=login_data)
        print(f"   Login status: {login_response.status_code}")
        print(f"   Login response: {login_response.json()}")
        
        # Get session cookies
        cookies = login_response.cookies
        
        # Test products endpoint
        print("\n📦 Testing products endpoint...")
        products_response = requests.get(f"{base_url}/api/products", cookies=cookies)
        print(f"   Products status: {products_response.status_code}")
        products_data = products_response.json()
        print(f"   Products count: {len(products_data) if isinstance(products_data, list) else 'N/A'}")
        if isinstance(products_data, list) and len(products_data) > 0:
            print(f"   First product: {products_data[0]}")
        
        # Test sales endpoint
        print("\n💰 Testing sales endpoint...")
        sales_response = requests.get(f"{base_url}/api/sales", cookies=cookies)
        print(f"   Sales status: {sales_response.status_code}")
        sales_data = sales_response.json()
        print(f"   Sales count: {len(sales_data) if isinstance(sales_data, list) else 'N/A'}")
        if isinstance(sales_data, list) and len(sales_data) > 0:
            print(f"   First sale: {sales_data[0]}")
            
        # Test debug endpoints
        print("\n🐛 Testing debug endpoints...")
        debug_db = requests.get(f"{base_url}/api/debug/database", cookies=cookies)
        print(f"   Database debug: {debug_db.json()}")
        
        debug_products = requests.get(f"{base_url}/api/debug/products", cookies=cookies)
        print(f"   Products debug: {debug_products.json()}")
        
    except Exception as e:
        print(f"❌ Error testing API: {e}")

if __name__ == "__main__":
    test_api()