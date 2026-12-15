import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from selenium.webdriver.common.by import By

#Submit valid customer information (Positive Test)
def test_customer_info(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.open()

    cart_page = CartPage(driver)
    cart_page.open_cart()
    cart_page.checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.open()
    checkout_page.info("Test", "Password", "6T0A1")

    assert "checkout-step-two.html" in driver.current_url

#Negative Tests
@pytest.mark.parametrize(
    "fname, lname, zip",
    [
        ("", "Password", ""),
        ("Test", "", ""),
        ("Test", "Password", "6T0A"),
        ("", "", "")
    ]
    )
def test_info_invalid_credentials(driver, fname, lname, zip):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.open()

    cart_page = CartPage(driver)
    cart_page.open_cart()
    cart_page.checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.open()
    checkout_page.info(fname, lname, zip)

    assert checkout_page.get_error_message() != ""

#Enter numeric postal code (Positive Test)
def test_numeric_postal_code(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.open()

    cart_page = CartPage(driver)
    cart_page.open_cart()
    cart_page.checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.open()
    checkout_page.info("Test", "Password", "6000")

    assert "checkout-step-two.html" in driver.current_url

# Verify checkout information fields
def test_checkout_fields_displayed(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.open()

    cart_page = CartPage(driver)
    cart_page.open_cart()
    cart_page.checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.open()

    assert driver.find_element(By.ID, "first-name").is_displayed()
    assert driver.find_element(By.ID, "last-name").is_displayed()
    assert driver.find_element(By.ID, "postal-code").is_displayed()

# Cancel checkout
def test_cancel_checkout(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.open()

    cart_page = CartPage(driver)
    cart_page.open_cart()
    cart_page.checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.open()

    driver.find_element(By.ID, "cancel").click()

    assert "cart.html" in driver.current_url