import urllib.request
import urllib.parse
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
        login_data_json = json.dumps(login_data).encode('utf-8')
        login_request = urllib.request.Request(
            f"{base_url}/login",
            data=login_data_json,
            headers={'Content-Type': 'application/json'}
        )
        
        login_response = urllib.request.urlopen(login_request)
        login_result = json.loads(login_response.read().decode('utf-8'))
        print(f"   Login status: {login_response.status}")
        print(f"   Login response: {login_result}")
        
        # Get cookies from response
        cookies = login_response.headers.get('Set-Cookie', '')
        print(f"   Cookies: {cookies}")
        
        # Test products endpoint
        print("\n📦 Testing products endpoint...")
        products_request = urllib.request.Request(f"{base_url}/api/products")
        if cookies:
            products_request.add_header('Cookie', cookies)
            
        products_response = urllib.request.urlopen(products_request)
        products_data = json.loads(products_response.read().decode('utf-8'))
        print(f"   Products status: {products_response.status}")
        print(f"   Products count: {len(products_data) if isinstance(products_data, list) else 'N/A'}")
        if isinstance(products_data, list) and len(products_data) > 0:
            print(f"   First product: {products_data[0]}")
        
        # Test debug endpoints
        print("\n🐛 Testing debug endpoints...")
        debug_request = urllib.request.Request(f"{base_url}/api/debug/database")
        if cookies:
            debug_request.add_header('Cookie', cookies)
            
        debug_response = urllib.request.urlopen(debug_request)
        debug_data = json.loads(debug_response.read().decode('utf-8'))
        print(f"   Database debug: {debug_data}")
        
    except Exception as e:
        print(f"❌ Error testing API: {e}")

if __name__ == "__main__":
    test_api()