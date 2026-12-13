from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

class InventoryPage:

    INVENTORY_ITEM = (By.CLASS_NAME, "inventory_item")
    INVENTORY_ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    INVENTORY_ITEM_PRICE = (By.CLASS_NAME, "inventory_item_price")

    ADD_TO_CART = (By.XPATH, '//*[@id="add-to-cart-sauce-labs-backpack"]')
    ADD_MULTIPLE_PRODUCTS = (By.XPATH, "//button[text()='Add to cart']")

    REMOVE_BUTTON = (By.ID, "remove-sauce-labs-backpack")
    
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        self.driver.get("https://www.saucedemo.com/inventory.html")

    def get_inventory_items(self):
        return self.wait.until(EC.presence_of_all_elements_located(self.INVENTORY_ITEM))

    def get_inventory_name(self):
        return [item.find_element(*self.INVENTORY_ITEM_NAME).text for item in self.get_inventory_items()]

    def get_inventory_price(self):
        return [float(item.find_element(*self.INVENTORY_ITEM_PRICE).text.replace("$", ""))for item in self.get_inventory_items()]

    def get_cart_badge_count(self):
        badge = self.driver.find_elements(*self.CART_BADGE)
        return int(badge[0].text) if badge else 0

    def add_to_cart(self, index=0):
        buttons = self.driver.find_elements(*self.ADD_TO_CART)
        buttons[index].click()

    def add_multiple_products(self, quantity):
        buttons = self.wait.until(EC.presence_of_all_elements_located(self.ADD_MULTIPLE_PRODUCTS))

        for button in buttons[:quantity]:
            button.click()

    def remove_from_cart(self):
        button = self.wait.until(EC.visibility_of_element_located((self.REMOVE_BUTTON)))
        button.click()

    def sort_products(self, option):
        dropdown = self.wait.until(EC.element_to_be_clickable(self.SORT_DROPDOWN))
        Select(dropdown).select_by_value(option)
