# Diplom_2 — автотесты API Stellar Burgers

Тестируется API учебного сервиса [Stellar Burgers](https://stellarburgers.education-services.ru/). [Документация API](https://code.s3.yandex.net/qa-automation-engineer/python-full/diploma/Api-Stellar_Burgers.pdf).

## Структура
- `data.py` — URL ручек, тексты ошибок
- `helpers.py` — генерация данных и методы для запросов к API (с шагами Allure)
- `tests/conftest.py` — фикстуры: пользователь создаётся перед тестом и удаляется после
- `tests/test_create_user.py` — создание пользователя
- `tests/test_login_user.py` — логин пользователя
- `tests/test_create_order.py` — создание заказа
- `allure_results/` — результаты прогона для отчёта Allure

## Расхождение с документацией
В документации сказано, что заказы могут делать только авторизованные пользователи. Фактически `POST /api/orders` без токена возвращает 200 и номер заказа, но без данных о владельце. Тест проверяет фактическое поведение сервера.

## Запуск
```bash
pip install -r requirements.txt
pytest                       # результаты пишутся в allure_results
allure serve allure_results  # открыть отчёт
```
