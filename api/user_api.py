import requests
from config.settings import get_base_url

BASE_URL = get_base_url()

def create_user(user_data):
    return requests.post(f"{BASE_URL}/api/v1/users", json=user_data)

def get_user(user_id):
    return requests.get(f"{BASE_URL}/api/v1/users/{user_id}")

def update_user(user_id, email):
    return requests.put(f"{BASE_URL}/api/v1/users/{user_id}", json={"email": email})

def delete_user(user_id):
    return requests.delete(f"{BASE_URL}/api/v1/users/{user_id}")

def query_users(params=None):
    return requests.get(f"{BASE_URL}/api/v1/users", params=params)
