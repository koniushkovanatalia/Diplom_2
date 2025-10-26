import pytest
import requests
import allure
from data import BASE_URL, ENDPOINTS, STATUS_CODES
from generator import random_email, random_password, random_name

class TestsUserLogin:

    @allure.title('Проверка успешного входа существующего пользователя. POST /api/auth/login')
    def test_login_existing_user(self, login_user):
        body = login_user

        with allure.step("Проверяем наличие accessToken и refreshToken"):
            assert body["accessToken"], "accessToken отсутствует"
            assert body["refreshToken"], "refreshToken отсутствует"

        with allure.step("Проверяем данные пользователя"):
            assert body["user_data"]["email"], "email отсутствует"
            assert body["user_data"]["name"], "name отсутствует"

    @allure.title('Проверка ошибки при некорректном логине или пароле. POST /api/auth/login')
    @pytest.mark.parametrize('data_setup', [
        {"password": random_password(), "name": random_name()}, # нет email
        {"email": random_email(), "name": random_name()}, # нет password
    ])
    def test_login_missing_or_incorrect_fields(self, data_setup):
        with allure.step("Отправляем POST-запрос без одного из обязательных полей"):
            response = requests.post(f"{BASE_URL}{ENDPOINTS['LOGIN_USER']}", json=data_setup)

        with allure.step("Проверяем, что статус-код равен 401"):
            assert response.status_code == STATUS_CODES['UNAUTHORIZED'], (
            f"Ожидалось {STATUS_CODES['UNAUTHORIZED']}, получено {response.status_code}. "
            f"Ответ: {response.text}"
        )

        with allure.step("Проверяем сообщение об ошибке"):
            body = response.json()
            assert body.get("success") is False, f"Ожидалось success=False, получено {body.get('success')}"
            assert body.get("message") == "email or password are incorrect", (
            f"Неверное сообщение: {body.get('message')}"
            )



