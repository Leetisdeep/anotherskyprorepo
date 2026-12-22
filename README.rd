### Инструкция по запуску тестов для наставника

1. Создайте файл `.env` в корне репозитория по шаблону `lesson_08/.env.example`.
2. Укажите актуальный Bearer-токен в переменной `YOUGILE_TOKEN` (и при необходимости `YOUGILE_BASE_URL=https://yougile.com`).
3. Установите зависимости: `pip install requests pytest python-dotenv`
4. Запустите тесты командой: `pytest lesson_08`
