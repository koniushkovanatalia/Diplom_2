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
    assert register_response.status_code == STATUS_CODES["OK"]

    tokens = register_response.json()
    access_token = tokens.get("accessToken")
    refresh_token = tokens.get("refreshToken")
    assert access_token

    yield {
        "user_data": valid_user_data,
        "accessToken": access_token,
        "refreshToken": refresh_token
    }

    headers = {"Authorization": access_token}
    delete_response = requests.delete(delete_url, headers=headers)
    if delete_response.status_code != STATUS_CODES["OK"]:
        print(f"Не удалось удалить пользователя: {delete_response.text}")

# логин пользователя
@pytest.fixture
def login_user(create_user):
    login_data = {
        "email": create_user["user_data"]["email"],
        "password": create_user["user_data"]["password"]
    }

    response = requests.post(f"{BASE_URL}{ENDPOINTS['LOGIN_USER']}", json=login_data)
    assert response.status_code == STATUS_CODES['OK'], (
        f"Не удалось авторизовать пользователя: {response.status_code}, {response.text}"
    )

    body = response.json()
    return {
        "user_data": create_user["user_data"],
        "accessToken": body["accessToken"],
        "refreshToken": body["refreshToken"]
    }