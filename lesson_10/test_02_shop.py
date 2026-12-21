import allure
from selenium import webdriver
from pages.login_page import LoginPage
from pages.main_shop_page import MainShopPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


@allure.title("Оформление заказа в интернет-магазине SauceDemo")
@allure.description(
    "Авторизация, добавление трех товаров в корзину и проверка итоговой суммы."
)
@allure.feature("Интернет-магазин")
@allure.severity(allure.severity_level.CRITICAL)
def test_shop_purchase() -> None:
    driver = webdriver.Firefox()
    try:
        login_page = LoginPage(driver)
        main_page = MainShopPage(driver)
        cart_page = CartPage(driver)
        checkout_page = CheckoutPage(driver)

        with allure.step("Открыть сайт магазина и авторизоваться"):
            login_page.open()
            login_page.login("standard_user", "secret_sauce")

        with allure.step("Добавить три товара в корзину"):
            main_page.add_item_to_cart("Sauce Labs Backpack")
            main_page.add_item_to_cart("Sauce Labs Bolt T-Shirt")
            main_page.add_item_to_cart("Sauce Labs Onesie")

        with allure.step("Перейти в корзину и нажать Checkout"):
            main_page.go_to_cart()
            cart_page.click_checkout()

        with allure.step("Заполнить форму данными покупателя"):
            checkout_page.fill_customer_info("Иван", "Петров", "101000")

        with allure.step("Проверить, что итоговая сумма равна $58.29"):
            total_text = checkout_page.get_total_price()
            assert total_text == "Total: $58.29"
    finally:
        driver.quit()
