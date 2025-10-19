# 

import allure
import pytest
from api_user.user_api import UserAPI 

@allure.feature("User Management")
@allure.story("Create and Retrieve User")
class TestUserManagement:
    user_api = UserAPI()
    @allure.title("Test User Creation")
    def test_create_user(self):
        user_api = UserAPI()
        user_data = {
            "username": "testuser",
            "email": "testuser@example.com",
            "password": "securepassword"
        }

        with allure.step("Create a new user"):
            response = user_api.create_user(user_data)
            assert response.status_code == 200

        with allure.step("Verify user creation"):
            user_id = response.json()['data']['id']
            response = user_api.get_user(user_id)
            assert response.status_code == 200
            assert response.json()['data']['username'] == user_data['username']

    @allure.title("Test User Update")
    def test_update_user_email(self):
        user_api = UserAPI()
        user_data = {
            "username": "testuser",
            "email": "testuser@example.com",
            "password": "securepassword"
        }

        # Create a user first
        response = user_api.create_user(user_data)
        user_id = response.json()['data']['id']

        with allure.step("Update user email"):
            new_email = "newemail@example.com"
            response = user_api.update_user_email(user_id, new_email)
            assert response.status_code == 200

        with allure.step("Verify email update"):
            response = user_api.get_user(user_id)
            assert response.json()['data']['email'] == new_email
