# возвращает список первых n ID ингредиентов
def get_first_n_ingredient_ids(ingredients_data, n=2):
    return [item["_id"] for item in ingredients_data["data"][:n]]

# возвращает список всех ID ингредиентов
def get_all_ingredient_ids(ingredients_data):
    return [item["_id"] for item in ingredients_data["data"]]