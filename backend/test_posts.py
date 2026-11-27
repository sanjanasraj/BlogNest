
import requests

BASE_URL = "http://127.0.0.1:5000"

session = requests.Session()

# Login
login_data = {
    "email": "sanjana_test@example.com",
    "password": "test123"
}

response = session.post(
    f"{BASE_URL}/api/auth/login",
    json=login_data
)
print("LOGIN:", response.status_code, response.json())

# Create post
post_data = {
    "title": "My First Blog",
    "content": "This is my first blog post using BlogNest!"
}

response = session.post(
    f"{BASE_URL}/api/posts/",
    json=post_data
)
print("CREATE POST:", response.status_code, response.json())

post_id = response.json().get("post_id")

# Get all posts
response = session.get(f"{BASE_URL}/api/posts/")
print("ALL POSTS:", response.status_code, response.json())

# Get one post
response = session.get(f"{BASE_URL}/api/posts/{post_id}")
print("SINGLE POST:", response.status_code, response.json())

# Update post
updated_data = {
    "title": "My Updated Blog",
    "content": "This blog post has been updated!"
}

response = session.put(
    f"{BASE_URL}/api/posts/{post_id}",
    json=updated_data
)
print("UPDATE POST:", response.status_code, response.json())

# Delete post
response = session.delete(
    f"{BASE_URL}/api/posts/{post_id}"
)
print("DELETE POST:", response.status_code, response.json())
