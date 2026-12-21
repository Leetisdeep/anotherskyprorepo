from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class MainShopPage:
    """Page Object для каталога товаров интернет-магазина."""

    def __init__(self, driver: WebDriver) -> None:
        """
        Инициализирует страницу каталога товаров.

        :param driver: Экземпляр веб-драйвера Selenium.
        """
        self.driver = driver

    def add_item_to_cart(self, item_name: str) -> None:
        """
        Добавляет товар в корзину по его названию.

        :param item_name: Название товара в каталоге.
        """
        xpath = (
            f"//div[text()='{item_name}']/ancestor::div"
            "[@class='inventory_item']//button"
        )
        self.driver.find_element(By.XPATH, xpath).click()

    def go_to_cart(self) -> None:
        """Переходит на страницу корзины."""
        self.driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
