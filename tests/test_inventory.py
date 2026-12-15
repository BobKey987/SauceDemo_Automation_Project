from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from selenium.webdriver.common.by import By

#Verify inventory page loading
def test_inventory_page_displayed(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.open()

    assert "inventory.html" in driver.current_url

#Verify product count
def test_product_count(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.open()

    assert len(inventory_page.get_inventory_items()) == 6

#Verify product names
def test_product_names(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.open()

    product_names = inventory_page.get_inventory_name()

    expected_names = [
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light",
        "Sauce Labs Bolt T-Shirt",
        "Sauce Labs Fleece Jacket",
        "Sauce Labs Onesie",
        "Test.allTheThings() T-Shirt (Red)"
    ]

    assert product_names == expected_names

#Verify product prices
def test_product_prices(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.open()

    product_prices = inventory_page.get_inventory_price()

    expected_prices = [
        29.99,
        9.99,
        15.99,
        49.99,
        7.99,
        15.99
    ]

    assert product_prices == expected_prices

#Add one product to cart
def test_add_to_cart(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.open()

    inventory_page.add_to_cart()

    assert inventory_page.get_cart_badge_count() == 1

#Add multiple products
def test_add_multiple(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.open()

    inventory_page.add_multiple_products(3)

    assert inventory_page.get_cart_badge_count() == 3

#Remove product from inventory
def test_remove_product(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.open()

    inventory_page.add_to_cart()

    assert inventory_page.get_cart_badge_count() == 1

    inventory_page.remove_from_cart()

    assert inventory_page.get_cart_badge_count() == 0

#Sort products A to Z
def test_sort_products_az(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.open()
    inventory_page.sort_products("az")

    product_names = inventory_page.get_inventory_name()

    assert product_names == sorted(product_names)

#Sort products Z to A
def test_sort_products_za(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.open()
    inventory_page.sort_products("za")

    product_names = inventory_page.get_inventory_name()

    assert product_names == sorted(product_names, reverse=True)

#Sort products by price low to high
def test_sort_products_lohi(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.open()
    inventory_page.sort_products("lohi")

    product_prices = inventory_page.get_inventory_price()

    assert product_prices == sorted(product_prices)

#Sort products by price high to low
def test_sort_products_hilo(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.open()
    inventory_page.sort_products("hilo")

    product_prices = inventory_page.get_inventory_price()

    assert product_prices == sorted(product_prices, reverse=True)


#Verify sort dropdown options
def test_sort_dropdown_options(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.open()

    options = driver.find_elements(By.CSS_SELECTOR, ".product_sort_container option")

    assert len(options) == 4


#Verify Add to Cart button changes to Remove
def test_add_button_changes_to_remove(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.open()
    inventory_page.add_to_cart()

    button = driver.find_element(By.ID, "remove-sauce-labs-backpack")

    assert button.text == "Remove"
