import allure
import pytest
import requests

from data import BASE_URL, ENDPOINTS, STATUS_CODES
from generator import random_email, random_password, random_name


class TestsCreateUser:

    @allure.title('Проверка успешного создания пользователя. POST /api/auth/register')
    def test_create_user_success(self, valid_user_data):
        with allure.step("Отправляем POST-запрос на создание пользователя"):
            response = requests.post(f"{BASE_URL}{ENDPOINTS['CREATE_USER']}", json=valid_user_data)

        with allure.step("Проверяем, что статус-код равен 200"):
            assert response.status_code == STATUS_CODES['OK'], (
                f"Ожидалось {STATUS_CODES['OK']}, получено {response.status_code}. "
                f"Ответ: {response.text}"
            )

        with allure.step("Проверяем, что success=True и в ответе есть accessToken"):
            body = response.json()
            assert body.get("success") is True, f"Ожидалось success=True, получено: {body}"
            assert "accessToken" in body, f"В ответе отсутствует accessToken: {body}"

    @allure.title('Проверка, что нельзя создать двух одинаковых пользователей. POST /api/auth/register')
    def test_create_duplicate_user(self, create_user):
        create_body = create_user["user_data"]

        with allure.step("Отправляем POST-запрос с уже существующими данными пользователя"):
            response = requests.post(f"{BASE_URL}{ENDPOINTS['CREATE_USER']}", json=create_body)

        with allure.step("Проверяем, что статус-код равен 403"):
            assert response.status_code == STATUS_CODES['FORBIDDEN'], (
                f"Ожидалось {STATUS_CODES['FORBIDDEN']}, получено {response.status_code}. "
                f"Ответ: {response.text}"
            )

        with allure.step("Проверяем сообщение об ошибке"):
            body = response.json()
            assert body.get("success") is False, f"Ожидалось success=False, получено: {body}"
            assert body.get("message") == "User already exists", (
                f"Неверное сообщение: {body.get('message')}"
            )

    @allure.title('Проверка ошибки при отсутствии обязательных полей. POST /api/auth/register')
    @pytest.mark.parametrize('data_setup', [
        {"password": random_password(), "name": random_name()}, # нет email
        {"email": random_email(), "name": random_name()}, # нет password
        {"email": random_email(), "password": random_password()}, # нет name
    ])
    def test_create_user_missing_required_fields(self, data_setup):
        with allure.step("Отправляем POST-запрос без одного из обязательных полей"):
            response = requests.post(f"{BASE_URL}{ENDPOINTS['CREATE_USER']}", json=data_setup)

        with allure.step("Проверяем, что статус-код равен 403"):
            assert response.status_code == STATUS_CODES['FORBIDDEN'], (
                f"Ожидалось {STATUS_CODES['FORBIDDEN']}, получено {response.status_code}. "
                f"Ответ: {response.text}"
            )

        with allure.step("Проверяем сообщение об ошибке"):
            body = response.json()
            assert body.get("success") is False, f"Ожидалось success=False, получено: {body}"
            assert body.get("message") == "Email, password and name are required fields", (
                f"Неверное сообщение: {body.get('message')}"
            )