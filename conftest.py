import pytest
import requests
from generator import random_email, random_password, random_name
from data import BASE_URL, ENDPOINTS, STATUS_CODES

@pytest.fixture
def valid_user_data():
    return {
        "email": random_email(),
        "password": random_password(),
        "name": random_name()
    }
# создание пользователя
@pytest.fixture
def create_user(valid_user_data):
    register_url = f"{BASE_URL}{ENDPOINTS['CREATE_USER']}"
    delete_url = f"{BASE_URL}{ENDPOINTS['DELETE_USER']}"

    register_response = requests.post(register_url, json=valid_user_data)
    tokens = register_response.json()
    access_token = tokens.get("accessToken")
    refresh_token = tokens.get("refreshToken")

    yield {
        "user_data": valid_user_data,
        "accessToken": access_token,
        "refreshToken": refresh_token,
        "register_response": register_response
    }

    headers = {"Authorization": access_token}
    requests.delete(delete_url, headers=headers)

# логин пользователя
@pytest.fixture
def login_user(create_user):
    login_data = {
        "email": create_user["user_data"]["email"],
        "password": create_user["user_data"]["password"]
    }

    response = requests.post(f"{BASE_URL}{ENDPOINTS['LOGIN_USER']}", json=login_data)
    body = response.json()

    yield {
        "user_data": create_user["user_data"],
        "accessToken": body.get("accessToken"),
        "refreshToken": body.get("refreshToken"),
        "login_response": response
    }