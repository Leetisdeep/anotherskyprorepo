import allure
from selenium import webdriver
from pages.calculator_page import CalculatorPage


@allure.title("Сложение чисел в медленном калькуляторе")
@allure.description(
    "Проверяет корректность вычисления 7 + 8 с задержкой 45 секунд."
)
@allure.feature("Калькулятор")
@allure.severity(allure.severity_level.NORMAL)
def test_slow_calculator() -> None:
    driver = webdriver.Chrome()
    try:
        calc_page = CalculatorPage(driver)

        with allure.step("Открыть страницу калькулятора"):
            calc_page.open()

        with allure.step("Установить задержку вычисления 45 секунд"):
            calc_page.set_delay("45")

        with allure.step("Нажать кнопки 7, +, 8, ="):
            calc_page.click_button("7")
            calc_page.click_button("+")
            calc_page.click_button("8")
            calc_page.click_button("=")

        with allure.step("Проверить, что результат равен 15 через 45 секунд"):
            result = calc_page.get_result("15", timeout=50)
            assert result == "15"
    finally:
        driver.quit()
