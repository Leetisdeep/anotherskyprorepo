import pytest
from selenium import webdriver
from pages.calculator_page import CalculatorPage


@pytest.fixture
def driver():
    browser = webdriver.Chrome()
    yield browser
    browser.quit()


def test_slow_calculator(driver):
    calc_page = CalculatorPage(driver)
    calc_page.open()
    calc_page.set_delay("45")

    for btn in ["7", "+", "8", "="]:
        calc_page.click_button(btn)

    result = calc_page.get_result("15", timeout=50)
    assert result == "15"
