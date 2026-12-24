import random
import string

import allure
import requests

from data import Urls

TIMEOUT = 60


def generate_random_string(length=10):
    return ''.join(random.choices(string.ascii_lowercase, k=length))


def generate_user_payload():
    return {
        'email': f'{generate_random_string()}@example.com',
        'password': generate_random_string(),
        'name': generate_random_string(),
    }


class UserApi:

    @staticmethod
    @allure.step('Создать пользователя')
    def register(payload):
        return requests.post(Urls.REGISTER, json=payload, timeout=TIMEOUT)

    @staticmethod
    @allure.step('Залогинить пользователя')
    def login(payload):
        return requests.post(Urls.LOGIN, json=payload, timeout=TIMEOUT)

    @staticmethod
    @allure.step('Удалить пользователя')
    def delete(access_token):
        return requests.delete(Urls.USER, headers={'Authorization': access_token}, timeout=TIMEOUT)

    @staticmethod
    @allure.step('Удалить пользователя по email и паролю, если он был создан')
    def delete_by_credentials(email, password):
        response = UserApi.login({'email': email, 'password': password})
        if response.status_code == 200:
            UserApi.delete(response.json()['accessToken'])


class OrderApi:

    @staticmethod
    @allure.step('Получить список ингредиентов')
    def get_ingredients():
        return requests.get(Urls.INGREDIENTS, timeout=TIMEOUT)

    @staticmethod
    @allure.step('Создать заказ')
    def create(ingredients, access_token=None):
        headers = {'Authorization': access_token} if access_token else {}
        return requests.post(Urls.ORDERS, json={'ingredients': ingredients}, headers=headers, timeout=TIMEOUT)
