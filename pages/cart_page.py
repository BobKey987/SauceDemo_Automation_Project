from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
class CartPage(BasePage):

    SHOPPING_CART = (By.CLASS_NAME, "shopping_cart_link")
    CART_ITEM = (By.CLASS_NAME, "cart_item")
    CART_ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    CART_ITEM_PRICE = (By.CLASS_NAME, "inventory_item_price")

    REMOVE_BUTTON = (By.ID, "remove-sauce-labs-backpack")
    CONTINUE_SHOPPING = (By.ID, "continue-shopping")
    CHECKOUT = (By.ID, "checkout")

    REMOVE_ALL = (By.XPATH, "//button[text()='Remove']")

    def __init__(self, driver):
        super().__init__(driver)

    def open(self):
        self.driver.get("https://www.saucedemo.com/cart.html")

    def open_cart(self):
        button = self.wait.until(EC.element_to_be_clickable(self.SHOPPING_CART))
        button.click()

    def get_cart_items(self):
        return self.driver.find_elements(*self.CART_ITEM)

    def get_cart_name(self):
        return [item.find_element(*self.CART_ITEM_NAME).text for item in self.get_cart_items()]

    def get_cart_price(self):
        return [float(item.find_element(*self.CART_ITEM_PRICE).text.replace("$", ""))for item in self.get_cart_items()]

    def remove_from_cart(self):
        button = self.wait.until(EC.visibility_of_element_located((self.REMOVE_BUTTON)))
        button.click()

    def remove_all_products(self):
        while True:
            buttons = self.driver.find_elements(*self.REMOVE_ALL)

            if not buttons:
                break

            buttons[0].click()

    def continue_shopping(self):
        button = self.wait.until(EC.element_to_be_clickable((self.CONTINUE_SHOPPING)))
        button.click()

    def checkout(self):
        button = self.wait.until(EC.element_to_be_clickable((self.CHECKOUT)))
        button.click()
