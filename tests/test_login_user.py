import allure
import pytest

from data import Messages
from helpers import UserApi, generate_random_string


@allure.feature('Логин пользователя')
class TestLoginUser:

    @allure.title('Существующий пользователь может войти')
    def test_login_existing_user_success(self, registered_user):
        response = UserApi.login({
            'email': registered_user['email'],
            'password': registered_user['password'],
        })
        body = response.json()

        assert response.status_code == 200
        assert body['success'] is True
        assert body['user'] == {'email': registered_user['email'], 'name': registered_user['name']}
        assert body['accessToken'].startswith('Bearer ')
        assert body['refreshToken']

    @allure.title('Нельзя войти, если неверны поля: {wrong_fields}')
    @pytest.mark.parametrize('wrong_fields', [['email'], ['password'], ['email', 'password']])
    def test_login_with_wrong_credentials_unauthorized(self, registered_user, wrong_fields):
        payload = {'email': registered_user['email'], 'password': registered_user['password']}
        for field in wrong_fields:
            payload[field] = generate_random_string() + payload[field]
        response = UserApi.login(payload)

        assert response.status_code == 401
        assert response.json() == {'success': False, 'message': Messages.WRONG_CREDENTIALS}
