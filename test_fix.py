import requests
import json

def test_creation():
    base_url = "http://localhost:5000"
    
    # Login
    login_data = {"username": "admin", "password": "admin123"}
    
    try:
        print("🔐 Logging in...")
        login_response = requests.post(f"{base_url}/login", json=login_data)
        cookies = login_response.cookies
        
        # Test product creation
        print("\n📦 Testing product creation...")
        product_data = {
            "name": "Fixed Test Product",
            "category": "Electronics",
            "description": "This should work now!",
            "price": 199.99,
            "cost_price": 100.00,
            "quantity": 20,
            "reorder_level": 5,
            "sku": "FIXED-TEST-001"
        }
        
        product_response = requests.post(f"{base_url}/api/products", json=product_data, cookies=cookies)
        print(f"   Status: {product_response.status_code}")
        print(f"   Response: {product_response.json()}")
        
        # Test sale creation
        print("\n💰 Testing sale creation...")
        sale_data = {
            "product_id": 1,
            "quantity": 2,
            "unit_price": 99.99,
            "employee_id": 1,
            "customer_name": "Fixed Test Customer",
            "payment_method": "cash"
        }
        
        sale_response = requests.post(f"{base_url}/api/sales", json=sale_data, cookies=cookies)
        print(f"   Status: {sale_response.status_code}")
        print(f"   Response: {sale_response.json()}")
        
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_creation()