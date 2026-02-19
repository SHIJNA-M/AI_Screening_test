import requests
import json

BASE_URL = "http://localhost:5000/api"

def test_detailed_feedback():
    """Test the enhanced detailed feedback endpoint"""
    url = f"{BASE_URL}/feedback/detailed"
    data = {
        "user_id": 1,
        "rating": 4,
        "comment": "This is a comprehensive review of the application. It has good features but could use some improvements in the user interface design."
    }
    
    try:
        response = requests.post(url, json=data)
        print(f"Detailed Feedback Response: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except Exception as e:
        print(f"Error testing detailed feedback: {e}")

def test_enhanced_analytics():
    """Test the enhanced analytics endpoint"""
    url = f"{BASE_URL}/admin/analytics"
    
    try:
        response = requests.get(url)
        print(f"Enhanced Analytics Response: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except Exception as e:
        print(f"Error testing analytics: {e}")

def test_all_endpoints():
    """Test all available endpoints"""
    endpoints = [
        ("GET", "/admin/dashboard"),
        ("GET", "/admin/analytics")
    ]
    
    for method, endpoint in endpoints:
        url = f"{BASE_URL}{endpoint}"
        try:
            if method == "GET":
                response = requests.get(url)
            print(f"{method} {endpoint}: {response.status_code}")
            if response.status_code == 200:
                print("✅ Working")
            else:
                print(f"❌ Error: {response.text}")
        except Exception as e:
            print(f"❌ Connection Error: {e}")
        print()

if __name__ == "__main__":
    print("=== Testing Enhanced API Endpoints ===\n")
    
    print("1. Testing Detailed Feedback...")
    test_detailed_feedback()
    print()
    
    print("2. Testing Enhanced Analytics...")
    test_enhanced_analytics()
    print()
    
    print("3. Testing All GET Endpoints...")
    test_all_endpoints()
    
    print("=== Testing Complete ===")