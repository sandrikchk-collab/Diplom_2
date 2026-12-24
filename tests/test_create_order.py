import allure
import pytest

from data import INVALID_INGREDIENT_HASH, Messages
from helpers import OrderApi


@allure.feature('Создание заказа')
class TestCreateOrder:

    @allure.title('Авторизованный пользователь может создать заказ')
    def test_create_order_with_auth_success(self, registered_user, ingredients):
        response = OrderApi.create([ingredients['bun'], ingredients['main']], registered_user['access_token'])
        body = response.json()

        assert response.status_code == 200
        assert body['success'] is True
        assert body['order']['number'] > 0
        assert body['order']['owner']['email'] == registered_user['email']

    @allure.title('Заказ без авторизации создаётся, но без владельца')
    def test_create_order_without_auth_has_no_owner(self, ingredients):
        response = OrderApi.create([ingredients['bun'], ingredients['main']])
        body = response.json()

        assert response.status_code == 200
        assert body['success'] is True
        assert body['order']['number'] > 0
        assert 'owner' not in body['order']

    @allure.title('Можно создать заказ с ингредиентами: {types}')
    @pytest.mark.parametrize('types', [['bun'], ['bun', 'sauce'], ['bun', 'main', 'sauce']])
    def test_create_order_with_ingredients_contains_them(self, registered_user, ingredients, types):
        hashes = [ingredients[ingredient_type] for ingredient_type in types]
        response = OrderApi.create(hashes, registered_user['access_token'])
        body = response.json()

        assert response.status_code == 200
        assert [item['_id'] for item in body['order']['ingredients']] == hashes

    @allure.title('Нельзя создать заказ без ингредиентов')
    def test_create_order_without_ingredients_bad_request(self, registered_user):
        response = OrderApi.create([], registered_user['access_token'])

        assert response.status_code == 400
        assert response.json() == {'success': False, 'message': Messages.NO_INGREDIENTS}

    @allure.title('Заказ с неверным хешем ингредиента — ошибка сервера')
    def test_create_order_with_invalid_hash_server_error(self, registered_user):
        response = OrderApi.create([INVALID_INGREDIENT_HASH], registered_user['access_token'])

        assert response.status_code == 500
        assert 'Internal Server Error' in response.text
