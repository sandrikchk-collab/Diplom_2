import pytest

from helpers import OrderApi, UserApi, generate_user_payload


@pytest.fixture
def user_payload():
    """Данные нового пользователя. После теста пользователь удаляется, если был создан."""
    payload = generate_user_payload()
    yield payload
    UserApi.delete_by_credentials(payload['email'], payload['password'])


@pytest.fixture
def registered_user(user_payload):
    """Зарегистрированный пользователь: его данные и токен."""
    response = UserApi.register(user_payload)
    return {**user_payload, 'access_token': response.json()['accessToken']}


@pytest.fixture
def ingredients():
    """Хеши ингредиентов: по одному каждого типа (bun, main, sauce)."""
    data = OrderApi.get_ingredients().json()['data']
    return {item['type']: item['_id'] for item in data}
