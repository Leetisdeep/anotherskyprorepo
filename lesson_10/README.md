# Автотесты UI с использованием Page Object и Allure

Проект содержит UI-автотесты на Python (Selenium + Pytest) с отчетами Allure для проверки:
1. Медленного калькулятора (`test_01_calc.py`).
2. Интернет-магазина SauceDemo (`test_02_shop.py`).

## Установка зависимостей

```bash
pip install selenium pytest allure-pytest flake8
```

## Запуск тестов и формирование результатов Allure

Для запуска тестов с сохранением сырых результатов в папку `allure-results` выполните команду из корня репозитория:

```bash
pytest lesson_10 --alluredir=allure-results
```

## Просмотр сформированного отчета

Чтобы сгенерировать и открыть интерактивный HTML-отчет в браузере (требуется установленный Allure CLI):

```bash
allure serve allure-results
```

Или для генерации статического отчета в папку `allure-report`:

```bash
allure generate allure-results -o allure-report --clean
allure open allure-report
```
