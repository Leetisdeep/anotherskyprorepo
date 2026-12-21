from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CalculatorPage:
    def __init__(self, driver):
        self.driver = driver
        self.url = (
            "https://bonigarcia.dev/selenium-webdriver-java/"
            "slow-calculator.html"
        )
        self.delay_locator = (By.CSS_SELECTOR, "#delay")
        self.screen_locator = (By.CSS_SELECTOR, ".screen")

    def open(self):
        self.driver.get(self.url)

    def set_delay(self, seconds: str):
        wait = WebDriverWait(self.driver, 10)
        delay_input = wait.until(
            EC.visibility_of_element_located(self.delay_locator)
        )
        delay_input.clear()
        delay_input.send_keys(seconds)

    def click_button(self, label: str):
        wait = WebDriverWait(self.driver, 10)
        button = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, f"//span[text()='{label}']")
            )
        )
        button.click()

    def get_result(self, expected_value: str, timeout: int = 50) -> str:
        wait = WebDriverWait(self.driver, timeout)
        wait.until(
            EC.text_to_be_present_in_element(
                self.screen_locator, expected_value
            )
        )
        return self.driver.find_element(*self.screen_locator).text
