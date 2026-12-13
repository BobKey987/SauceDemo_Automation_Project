from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

#Open Shopping Cart
def test_open_cart(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.open()

    cart_page = CartPage(driver)
    cart_page.open_cart()

    assert "cart.html" in driver.current_url

#Verify selected product
def test_selected_product(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.open()

    inventory_page.add_to_cart()

    cart_page = CartPage(driver)
    cart_page.open_cart()

    cart_items = cart_page.get_cart_name()

    assert "Sauce Labs Backpack" in cart_items

#Verify product price
def test_product_price(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.open()

    inventory_page.add_to_cart()

    cart_page = CartPage(driver)
    cart_page.open_cart()

    cart_items = cart_page.get_cart_price()

    assert 29.99 in cart_items

#Remove product from cart
def test_remove_product(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.open()

    inventory_page.add_to_cart()

    cart_page = CartPage(driver)
    cart_page.open_cart()

    cart_page.remove_from_cart()
    cart_items = cart_page.get_cart_name()

    assert "Sauce Labs Backpack" not in cart_items

#Remove all products
def test_remove_all(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.open()

    inventory_page.add_multiple_products(3)

    cart_page = CartPage(driver)
    cart_page.open_cart()

    cart_page.remove_all_products()

    cart_items = cart_page.get_cart_name()
    assert len(cart_items) == 0

#Continue shopping
def test_continue_shopping(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.open()

    cart_page = CartPage(driver)
    cart_page.open_cart()

    cart_page.continue_shopping()

    assert "inventory.html" in driver.current_url

#Proceed to checkout
def test_proceed_to_checkout(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.open()

    cart_page = CartPage(driver)
    cart_page.open_cart()

    cart_page.checkout()

    assert "checkout-step-one.html" in driver.current_url