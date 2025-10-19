import requests
from config import BASE_URL

class UserAPI:
    def create_user(self, user_data):
        response = requests.post(f"{BASE_URL}/api/v1/users", json=user_data)
        return response

    def get_user(self, user_id):
        response = requests.get(f"{BASE_URL}/api/v1/users/{user_id}")
        return response

    def update_user_email(self, user_id, email):
        response = requests.put(f"{BASE_URL}/api/v1/users/{user_id}", json={"email": email})
        return response

    def delete_user(self, user_id):
        response = requests.delete(f"{BASE_URL}/api/v1/users/{user_id}")
        return response

    def batch_query_users(self, params):
        response = requests.get(f"{BASE_URL}/api/v1/users", params=params)
        return response
