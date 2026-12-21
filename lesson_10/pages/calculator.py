from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CalculatorPage:
    """Page Object для страницы медленного калькулятора."""

    def __init__(self, driver: WebDriver) -> None:
        """
        Инициализирует страницу калькулятора.

        :param driver: Экземпляр веб-драйвера Selenium.
        """
        self.driver = driver
        self.url = (
            "https://bonigarcia.dev/selenium-webdriver-java/"
            "slow-calculator.html"
        )

    def open(self) -> None:
        """Открывает страницу калькулятора в браузере."""
        self.driver.get(self.url)

    def set_delay(self, seconds: str) -> None:
        """
        Устанавливает задержку вычисления результата.

        :param seconds: Время задержки в секундах (строкой).
        """
        delay_input = self.driver.find_element(By.CSS_SELECTOR, "#delay")
        delay_input.clear()
        delay_input.send_keys(seconds)

    def click_button(self, label: str) -> None:
        """
        Нажимает на кнопку калькулятора с указанным текстом.

        :param label: Текст на кнопке (цифра, оператор или '=').
        """
        button = self.driver.find_element(
            By.XPATH, f"//span[text()='{label}']"
        )
        button.click()

    def get_result(self, expected_result: str, timeout: int) -> str:
        """
        Ожидает появления ожидаемого результата на экране и возвращает его.

        :param expected_result: Ожидаемый текст результата.
        :param timeout: Максимальное время ожидания в секундах.
        :return: Текст, отображаемый на экране калькулятора.
        """
        screen_locator = (By.CSS_SELECTOR, ".screen")
        WebDriverWait(self.driver, timeout).until(
            EC.text_to_be_present_in_element(screen_locator, expected_result)
        )
        return self.driver.find_element(*screen_locator).text
