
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

# Create a post for testing comments
post_data = {
    "title": "Comment Testing Post",
    "content": "Testing the comment functionality."
}

response = session.post(
    f"{BASE_URL}/api/posts/",
    json=post_data
)
print("CREATE POST:", response.status_code, response.json())

post_id = response.json()["post_id"]

# Add comment
comment_data = {
    "content": "This is my first comment!"
}

response = session.post(
    f"{BASE_URL}/api/posts/{post_id}/comments",
    json=comment_data
)
print("ADD COMMENT:", response.status_code, response.json())

comment_id = response.json()["comment_id"]

# Get comments
response = session.get(
    f"{BASE_URL}/api/posts/{post_id}/comments"
)
print("GET COMMENTS:", response.status_code, response.json())

# Update comment
updated_comment = {
    "content": "This is my updated comment!"
}

response = session.put(
    f"{BASE_URL}/api/{comment_id}",
    json=updated_comment
)
print("UPDATE COMMENT:", response.status_code, response.json())

# Delete comment
response = session.delete(
    f"{BASE_URL}/api/{comment_id}"
)
print("DELETE COMMENT:", response.status_code, response.json())

# Delete testing post
response = session.delete(
    f"{BASE_URL}/api/posts/{post_id}"
)
print("DELETE TEST POST:", response.status_code, response.json())
