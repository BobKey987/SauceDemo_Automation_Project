from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.overview_page import OverviewPage
from selenium.webdriver.common.by import By

#Verify checkout item list
def test_checkout_list(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.open()
    inventory_page.add_multiple_products(3)

    cart_page = CartPage(driver)
    cart_page.open_cart()
    cart_page.checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.open()
    checkout_page.info("Test", "Password", "6T0A1")

    overview_page = OverviewPage(driver)

    checkout_items = overview_page.get_item_names()

    assert len(checkout_items) == 3

#Verify item total
def test_item_total(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.open()
    inventory_page.add_multiple_products(3)

    cart_page = CartPage(driver)
    cart_page.open_cart()
    cart_page.checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.open()
    checkout_page.info("Test", "Password", "6T0A1")

    overview_page = OverviewPage(driver)

    item_prices = overview_page.get_item_prices()
    subtotal = overview_page.get_subtotal()

    assert round(sum(item_prices), 2) == subtotal

# Verify tax calculation
def test_tax_calculation(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.open()
    inventory_page.add_multiple_products(3)

    cart_page = CartPage(driver)
    cart_page.open_cart()
    cart_page.checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.open()
    checkout_page.info("Test", "Password", "6T0A1")

    overview_page = OverviewPage(driver)

    subtotal = overview_page.get_subtotal()
    actual_tax = overview_page.get_tax()

    expected_tax = round(subtotal * 0.08, 2)

    assert actual_tax == expected_tax

#Verify final total
def test_final_total(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.open()
    inventory_page.add_multiple_products(3)

    cart_page = CartPage(driver)
    cart_page.open_cart()
    cart_page.checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.open()
    checkout_page.info("Test", "Password", "6T0A1")

    overview_page = OverviewPage(driver)

    subtotal = overview_page.get_subtotal()
    actual_tax = overview_page.get_tax()

    expected_final = round(subtotal + actual_tax, 2)

    assert overview_page.get_total() == expected_final

#Click Cancel
def test_click_cancel(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.open()
    inventory_page.add_multiple_products(3)

    cart_page = CartPage(driver)
    cart_page.open_cart()
    cart_page.checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.open()
    checkout_page.info("Test", "Password", "6T0A1")

    overview_page = OverviewPage(driver)
    overview_page.cancel()

    assert "inventory.html" in driver.current_url

#Click Finish
def test_click_finish(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.open()
    inventory_page.add_multiple_products(3)

    cart_page = CartPage(driver)
    cart_page.open_cart()
    cart_page.checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.open()
    checkout_page.info("Test", "Password", "6T0A1")

    overview_page = OverviewPage(driver)
    overview_page.finish()

    assert "checkout-complete.html" in driver.current_url

# Verify Back Home button
def test_back_home_button_displayed(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.open()
    inventory_page.add_multiple_products(3)

    cart_page = CartPage(driver)
    cart_page.open_cart()
    cart_page.checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.open()
    checkout_page.info("Test", "Password", "6000")

    overview_page = OverviewPage(driver)
    overview_page.finish()

    button = driver.find_element(By.ID, "back-to-products")

    assert button.is_displayed()

# Verify success message
def test_success_message(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.open()
    inventory_page.add_multiple_products(3)

    cart_page = CartPage(driver)
    cart_page.open_cart()
    cart_page.checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.open()
    checkout_page.info("Test", "Password", "6000")

    overview_page = OverviewPage(driver)
    overview_page.finish()

    success_message = driver.find_element(
        By.CLASS_NAME, "complete-header"
    ).text

    assert success_message == "Thank you for your order!"


# Click Back Home
def test_back_home(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.open()
    inventory_page.add_multiple_products(3)

    cart_page = CartPage(driver)
    cart_page.open_cart()
    cart_page.checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.open()
    checkout_page.info("Test", "Password", "6000")

    overview_page = OverviewPage(driver)
    overview_page.finish()

    back_home = driver.find_element(By.ID, "back-to-products")
    back_home.click()

    assert "inventory.html" in driver.current_url

#Verify payment information
def test_payment_information_displayed(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.open()
    inventory_page.add_multiple_products(3)

    cart_page = CartPage(driver)
    cart_page.open_cart()
    cart_page.checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.open()
    checkout_page.info("Test", "Password", "6000")

    payment_info = driver.find_element(
        By.CLASS_NAME, "summary_info"
    )

    assert payment_info.is_displayed()
