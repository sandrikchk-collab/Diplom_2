import allure
import pytest

from data import Messages
from helpers import UserApi


@allure.feature('Создание пользователя')
class TestCreateUser:

    @allure.title('Можно создать уникального пользователя')
    def test_create_unique_user_success(self, user_payload):
        response = UserApi.register(user_payload)
        body = response.json()

        assert response.status_code == 200
        assert body['success'] is True
        assert body['user'] == {'email': user_payload['email'], 'name': user_payload['name']}
        assert body['accessToken'].startswith('Bearer ')
        assert body['refreshToken']

    @allure.title('Нельзя создать пользователя, который уже зарегистрирован')
    def test_create_existing_user_forbidden(self, user_payload):
        UserApi.register(user_payload)
        response = UserApi.register(user_payload)

        assert response.status_code == 403
        assert response.json() == {'success': False, 'message': Messages.USER_EXISTS}

    @allure.title('Нельзя создать пользователя без поля {field}')
    @pytest.mark.parametrize('field', ['email', 'password', 'name'])
    def test_create_user_without_required_field_forbidden(self, user_payload, field):
        payload = {key: value for key, value in user_payload.items() if key != field}
        response = UserApi.register(payload)

        assert response.status_code == 403
        assert response.json() == {'success': False, 'message': Messages.REQUIRED_FIELDS}

    @allure.title('Нельзя создать пользователя с пустым полем {field}')
    @pytest.mark.parametrize('field', ['email', 'password', 'name'])
    def test_create_user_with_empty_required_field_forbidden(self, user_payload, field):
        response = UserApi.register({**user_payload, field: ''})

        assert response.status_code == 403
        assert response.json() == {'success': False, 'message': Messages.REQUIRED_FIELDS}
