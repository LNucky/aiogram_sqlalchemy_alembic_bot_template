Шаблон Telegram-бота на aiogram 3 + SQLAlchemy 2 (async) + PostgreSQL + Alembic

Запуск:
1. Создайте .env на основе .env.example
2. Убедитесь, что PostgreSQL запущен и база данных создана
3. alembic revision --autogenerate -m "initial"
4. alembic upgrade head
5. python main.py

Миграции:
  alembic revision --autogenerate -m "описание"
  alembic upgrade head

Инициализация Alembic в новом проекте:
  alembic init -t async alembic
