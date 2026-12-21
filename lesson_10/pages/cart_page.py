from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class CartPage:
    """Page Object для страницы корзины."""

    def __init__(self, driver: WebDriver) -> None:
        """
        Инициализирует страницу корзины.

        :param driver: Экземпляр веб-драйвера Selenium.
        """
        self.driver = driver

    def click_checkout(self) -> None:
        """Нажимает кнопку оформления заказа (Checkout)."""
        self.driver.find_element(By.ID, "checkout").click()
