
import requests

BASE_URL = "http://127.0.0.1:5000/api/auth"

session = requests.Session()

# Test registration
register_data = {
    "username": "Sanjana",
    "email": "sanjana_test@example.com",
    "password": "test123"
}

response = session.post(
    f"{BASE_URL}/register",
    json=register_data
)

print("REGISTER:", response.status_code, response.json())

# Test login
login_data = {
    "email": "sanjana_test@example.com",
    "password": "test123"
}

response = session.post(
    f"{BASE_URL}/login",
    json=login_data
)

print("LOGIN:", response.status_code, response.json())

# Test current user
response = session.get(f"{BASE_URL}/me")

print("CURRENT USER:", response.status_code, response.json())

# Test logout
response = session.post(f"{BASE_URL}/logout")

print("LOGOUT:", response.status_code, response.json())
