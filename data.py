BASE_URL = "https://stellarburgers.education-services.ru/"

ENDPOINTS = {
    "CREATE_USER": "api/auth/register",   # создание пользователя
    "DELETE_USER": "api/auth/user",       # удаление пользователя
    "LOGIN_USER": "api/auth/login",       # авторизация
    "INGREDIENTS": "api/ingredients",     # получение ингредиентов
    "ORDERS": "api/orders"                # создание заказа
}

STATUS_CODES = {
    "OK": 200,
    "CREATED": 201,
    "ACCEPTED": 202,
    "NO_CONTENT": 204,
    "BAD_REQUEST": 400,
    "UNAUTHORIZED": 401,
    "FORBIDDEN": 403,
    "NOT_FOUND": 404,
    "INTERNAL_ERROR": 500
}

