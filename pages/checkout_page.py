from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage

class CheckoutPage(BasePage):

    FIRST_NAME = (By. ID, "first-name")
    LAST_NAME = (By. ID, "last-name")
    ZIP_POSTAL_CODE = (By. ID, "postal-code")
    CONTINUE = (By. ID, "continue")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    def __init__(self, driver):
        super().__init__(driver)

    def open(self):
        self.driver.get("https://www.saucedemo.com/checkout-step-one.html")

    def info(self, fname, lname, zip):

        self.wait.until(EC.visibility_of_element_located(self.FIRST_NAME)).send_keys(fname)
        self.driver.find_element(*self.LAST_NAME).send_keys(lname)
        self.driver.find_element(*self.ZIP_POSTAL_CODE).send_keys(zip)
        self.driver.find_element(*self.CONTINUE).click()

    def get_error_message(self):

        return self.wait.until( EC.visibility_of_element_located( self.ERROR_MESSAGE )).text
