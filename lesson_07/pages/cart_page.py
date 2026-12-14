from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:
    def __init__(self, driver):
        self.driver = driver
        self.checkout_button = (By.ID, "checkout")
        self.cart_item_names = (By.CLASS_NAME, "inventory_item_name")

    def get_cart_items(self) -> list[str]:
        wait = WebDriverWait(self.driver, 10)
        elements = wait.until(
            EC.visibility_of_all_elements_located(self.cart_item_names)
        )
        return [el.text for el in elements]

    def click_checkout(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(
            EC.element_to_be_clickable(self.checkout_button)
        ).click()
