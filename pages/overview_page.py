from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage

class OverviewPage(BasePage):

    CART_LIST = (By.CLASS_NAME, "cart_list")
    CART_ITEM = (By.CLASS_NAME, "cart_item")
    CART_ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    CART_ITEM_PRICE = (By.CLASS_NAME, "inventory_item_price")

    SUBTOTAL_LABEL = (By.CLASS_NAME, "summary_subtotal_label")
    TAX_LABEL = (By.CLASS_NAME, "summary_tax_label")
    TOTAL_LABEL = (By.CLASS_NAME, "summary_total_label")

    CANCEL = (By.ID, "cancel")
    FINISH = (By.ID, "finish")

    def __init__(self, driver):
        super().__init__(driver)

    def open(self):
        self.driver.get("https://www.saucedemo.com/checkout-step-two.html")

    def get_checkout_items(self):
        return self.wait.until(EC.presence_of_all_elements_located(self.CART_ITEM))

    def get_item_names(self):
        return [item.find_element(*self.CART_ITEM_NAME).text for item in self.get_checkout_items()]

    def get_item_prices(self):
        return [float(item.find_element(*self.CART_ITEM_PRICE).text.replace("$", "")) for item in self.get_checkout_items()]

    def get_subtotal(self):
        text = self.driver.find_element(*self.SUBTOTAL_LABEL).text
        return float(text.split("$")[1])

    def get_tax(self):
        text = self.driver.find_element(*self.TAX_LABEL).text
        return float(text.split("$")[1])

    def get_total(self):
        text = self.driver.find_element(*self.TOTAL_LABEL).text
        return float(text.split("$")[1])

    def cancel(self):
        self.wait.until(EC.element_to_be_clickable(self.CANCEL)).click()

    def finish(self):
        self.wait.until(EC.element_to_be_clickable(self.FINISH)).click()
