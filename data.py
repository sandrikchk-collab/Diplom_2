class Urls:
    BASE = 'https://stellarburgers.education-services.ru/api'
    REGISTER = f'{BASE}/auth/register'
    LOGIN = f'{BASE}/auth/login'
    USER = f'{BASE}/auth/user'
    INGREDIENTS = f'{BASE}/ingredients'
    ORDERS = f'{BASE}/orders'


class Messages:
    USER_EXISTS = 'User already exists'
    REQUIRED_FIELDS = 'Email, password and name are required fields'
    WRONG_CREDENTIALS = 'email or password are incorrect'
    NO_INGREDIENTS = 'Ingredient ids must be provided'


INVALID_INGREDIENT_HASH = 'invalid_ingredient_hash'
