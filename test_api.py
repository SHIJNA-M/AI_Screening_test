import requests
import json


BASE_URL = "http://localhost:5000/api"

def test_signup():
    """Test user registration"""
    url = f"{BASE_URL}/signup"
    data = {
        "username": "testuser1",
        "email": "test1@example.com",
        "password": "password123"
    }
    response = requests.post(url, json=data)
    print(f"Signup Response: {response.status_code}")
    print(f"Response: {response.json()}")
    return response.json().get('user_id')

def test_signin():
    """Test user login"""
    url = f"{BASE_URL}/signin"
    data = {
        "username": "testuser1",
        "password": "password123"
    }
    response = requests.post(url, json=data)
    print(f"Signin Response: {response.status_code}")
    print(f"Response: {response.json()}")
    return response.json().get('user_id')

def test_feedback(user_id):
    """Test feedback submission with AI sentiment analysis"""
    url = f"{BASE_URL}/feedback"
    
 
    positive_data = {
        "user_id": user_id,
        "rating": 5,
        "comment": "This application is fantastic! Great user experience and amazing features."
    }
    response = requests.post(url, json=positive_data)
    print(f"Positive Feedback Response: {response.status_code}")
    print(f"Response: {response.json()}")
    
  
    negative_data = {
        "user_id": user_id,
        "rating": 2,
        "comment": "This application is terrible. Very poor design and functionality."
    }
    response = requests.post(url, json=negative_data)
    print(f"Negative Feedback Response: {response.status_code}")
    print(f"Response: {response.json()}")

def test_admin_login():
    """Test admin login"""
    url = f"{BASE_URL}/admin/login"
    data = {
        "username": "admin",
        "password": "admin123"
    }
    response = requests.post(url, json=data)
    print(f"Admin Login Response: {response.status_code}")
    print(f"Response: {response.json()}")

def test_admin_dashboard():
    """Test admin dashboard data"""
    url = f"{BASE_URL}/admin/dashboard"
    response = requests.get(url)
    print(f"Admin Dashboard Response: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")

if __name__ == "__main__":
    print("=== Testing AI Screening Test API ===\n")
    
    
    print("1. Testing User Registration...")
    user_id = test_signup()
    print()
    
    
    print("2. Testing User Login...")
    user_id = test_signin()
    print()
    
   
    print("3. Testing Feedback Submission...")
    if user_id:
        test_feedback(user_id)
    print()
    
   
    print("4. Testing Admin Login...")
    test_admin_login()
    print()
    
    
    print("5. Testing Admin Dashboard...")
    test_admin_dashboard()
    print()
    
    print("=== Testing Complete ===")