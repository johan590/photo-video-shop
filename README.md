# Диафрагма: магазин фото- и видеотехники (Django)

## Запуск
Windows: двойной клик по `start.bat` (нужен Python 3.10+).

Вручную (macOS/Linux):

    python3 -m venv venv && source venv/bin/activate
    pip install -r requirements.txt
    python manage.py makemigrations store
    python manage.py migrate
    python manage.py seed
    python manage.py runserver

Сайт: http://127.0.0.1:8000

## Тестовые аккаунты
- Администратор: admin / admin12345
- Клиент: client / client12345
