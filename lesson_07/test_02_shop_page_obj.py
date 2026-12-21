from selenium import webdriver
from pages.login_page import LoginPage
from pages.main_shop_page import MainShopPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_shop_checkout():
    driver = webdriver.Firefox()
    try:
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login_as("standard_user")

        shop_page = MainShopPage(driver)
        items = [
            "add-to-cart-sauce-labs-backpack",
            "add-to-cart-sauce-labs-bolt-t-shirt",
            "add-to-cart-sauce-labs-onesie",
        ]
        for item_id in items:
            shop_page.add_item_to_cart(item_id)
        shop_page.go_to_cart()

        cart_page = CartPage(driver)
        cart_page.click_checkout()

        checkout_page = CheckoutPage(driver)
        checkout_page.fill_customer_info("Иван", "Петров", "123456")
        checkout_page.click_continue()
        total_text = checkout_page.get_total_price()
    finally:
        driver.quit()

    assert total_text == "Total: $58.29"
