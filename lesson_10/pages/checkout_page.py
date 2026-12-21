from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class CheckoutPage:
    """Page Object для страниц оформления заказа и итогового расчета."""

    def __init__(self, driver: WebDriver) -> None:
        """
        Инициализирует страницу оформления заказа.

        :param driver: Экземпляр веб-драйвера Selenium.
        """
        self.driver = driver

    def fill_customer_info(
        self, first_name: str, last_name: str, postal_code: str
    ) -> None:
        """
        Заполняет форму данных покупателя и переходит к следующему шагу.

        :param first_name: Имя покупателя.
        :param last_name: Фамилия покупателя.
        :param postal_code: Почтовый индекс.
        """
        self.driver.find_element(By.ID, "first-name").send_keys(first_name)
        self.driver.find_element(By.ID, "last-name").send_keys(last_name)
        self.driver.find_element(By.ID, "postal-code").send_keys(postal_code)
        self.driver.find_element(By.ID, "continue").click()

    def get_total_price(self) -> str:
        """
        Считывает итоговую стоимость заказа со страницы обзора.

        :return: Строка с итоговой суммой (например, 'Total: $58.29').
        """
        return self.driver.find_element(
            By.CLASS_NAME, "summary_total_label"
        ).text
