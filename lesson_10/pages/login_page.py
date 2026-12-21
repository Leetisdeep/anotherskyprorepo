from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class LoginPage:
    """Page Object для страницы авторизации интернет-магазина SauceDemo."""

    def __init__(self, driver: WebDriver) -> None:
        """
        Инициализирует страницу авторизации.

        :param driver: Экземпляр веб-драйвера Selenium.
        """
        self.driver = driver
        self.url = "https://www.saucedemo.com/"

    def open(self) -> None:
        """Открывает главную страницу авторизации магазина."""
        self.driver.get(self.url)

    def login(self, username: str, password: str) -> None:
        """
        Выполняет вход пользователя в систему.

        :param username: Логин пользователя.
        :param password: Пароль пользователя.
        """
        self.driver.find_element(By.ID, "user-name").send_keys(username)
        self.driver.find_element(By.ID, "password").send_keys(password)
        self.driver.find_element(By.ID, "login-button").click()
