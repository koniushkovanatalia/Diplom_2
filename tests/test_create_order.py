import pytest
import requests
import allure
from data import BASE_URL, ENDPOINTS, STATUS_CODES
from helpers import get_first_n_ingredient_ids, get_all_ingredient_ids

class TestsCreateOrder:

    @allure.title('Проверка успешного создания заказа авторизованным пользователем. POST /api/orders')
    def test_create_order_with_auth(self, create_user):
        with allure.step("Получаем список ингредиентов"):
            ingredients_response = requests.get(f"{BASE_URL}{ENDPOINTS['INGREDIENTS']}")
            ingredients_data = ingredients_response.json()
            ingredient_ids = get_first_n_ingredient_ids(ingredients_data, n=2)

        with allure.step("Создаем заказ с токеном"):
            headers = {"Authorization": create_user["accessToken"]}
            order_response = requests.post(
                f"{BASE_URL}{ENDPOINTS['ORDERS']}",
                json={"ingredients": ingredient_ids},
                headers=headers
            )

        with allure.step("Проверяем, что заказ успешно создан"):
            assert order_response.status_code == STATUS_CODES['OK'], (
                f"Ожидалось {STATUS_CODES['OK']}, получено {order_response.status_code}. "
                f"Ответ: {order_response.text}"
            )

            body = order_response.json()
            assert body.get("success") is True, f"Ожидалось success=True, получено {body}"
            assert "order" in body, f"Ответ не содержит order: {body}"

    @allure.title('Проверка создания заказа без авторизации. POST /api/orders')
    def test_create_order_without_auth(self):
        with allure.step("Получаем список ингредиентов"):
            ingredients_response = requests.get(f"{BASE_URL}{ENDPOINTS['INGREDIENTS']}")
            ingredients_data = ingredients_response.json()
            ingredient_ids = get_first_n_ingredient_ids(ingredients_data, n=2)

        with allure.step("Создаем заказ без токена"):
            response = requests.post(
                f"{BASE_URL}{ENDPOINTS['ORDERS']}",
                json={"ingredients": ingredient_ids}
            )

        with allure.step("Проверяем, что заказ можно создать даже без авторизации"):
            assert response.status_code == STATUS_CODES['OK'], (
                f"Ожидалось {STATUS_CODES['OK']}, получено {response.status_code}. "
                f"Ответ: {response.text}"
            )
            assert response.json().get("success") is True, f"Ожидалось success=True, получено {response.json()}"

    @allure.title('Проверка создания заказа с ингредиентами. POST /api/orders')
    def test_create_order_with_ingredients(self):
        with allure.step("Получаем список ингредиентов"):
            response = requests.get(f"{BASE_URL}{ENDPOINTS['INGREDIENTS']}")
            assert response.status_code == STATUS_CODES["OK"], (
                f"Ожидалось {STATUS_CODES['OK']}, получено {response.status_code}"
            )
            ingredients = get_all_ingredient_ids(response.json())
            assert ingredients, "Список ингредиентов пуст"

        with allure.step("Создаем заказ с валидными ингредиентами"):
            order_data = {"ingredients": ingredients[:2]}  # берем первые два ингредиента
            response = requests.post(f"{BASE_URL}{ENDPOINTS['ORDERS']}", json=order_data)

        with allure.step("Проверяем успешное создание заказа"):
            assert response.status_code == STATUS_CODES["OK"], (
                f"Ожидалось {STATUS_CODES['OK']}, получено {response.status_code}. "
                f"Ответ: {response.text}"
            )
            body = response.json()
            assert body.get("success") is True, f"Ожидалось success=True, получено {body}"
            assert "order" in body, "В ответе нет информации о заказе"
            assert body["order"].get("number"), "В заказе отсутствует номер"

    @allure.title('Проверка создания заказа без ингредиентов. POST /api/orders')
    def test_create_order_without_ingredients(self, create_user):
        with allure.step("Пытаемся создать заказ без ингредиентов"):
            headers = {"Authorization": create_user["accessToken"]}
            response = requests.post(
                f"{BASE_URL}{ENDPOINTS['ORDERS']}",
                json={"ingredients": []},
                headers=headers
            )

        with allure.step("Проверяем, что возвращается ошибка 400 и сообщение об обязательных ингредиентах"):
            assert response.status_code == STATUS_CODES['BAD_REQUEST'], (
                f"Ожидалось {STATUS_CODES['BAD_REQUEST']}, получено {response.status_code}. "
                f"Ответ: {response.text}"
            )
            body = response.json()
            assert body.get("success") is False, f"Ожидалось success=False, получено {body}"
            assert body.get("message") == "Ingredient ids must be provided", (
                f"Неверное сообщение: {body.get('message')}"
            )

    @allure.title('Проверка создания заказа с неверным хешем ингредиента. POST /api/orders')
    def test_create_order_with_incorrect_hash(self, create_user):
        with allure.step("Создаем заказ с невалидным ID ингредиента"):
            headers = {"Authorization": create_user["accessToken"]}
            response = requests.post(
                f"{BASE_URL}{ENDPOINTS['ORDERS']}",
                json={"ingredients": ["invalid_hash_123"]},
                headers=headers
            )

        with allure.step("Проверяем, что сервер возвращает 500 Internal Server Error"):
            assert response.status_code == STATUS_CODES['INTERNAL_ERROR'], (
                f"Ожидалось {STATUS_CODES['INTERNAL_ERROR']}, получено {response.status_code}. "
                f"Ответ: {response.text}"
            )
