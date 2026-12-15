from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage

# Logout from application
def test_logout(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    wait = WebDriverWait(driver, 10)

    menu_button = wait.until(EC.element_to_be_clickable((By.ID, "react-burger-menu-btn")))
    menu_button.click()

    logout_button = wait.until(EC.element_to_be_clickable((By.ID, "logout_sidebar_link")))
    logout_button.click()

    assert driver.current_url == "https://www.saucedemo.com/"

# Access inventory after logout
def test_access_inventory_after_logout(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    wait = WebDriverWait(driver, 10)

    menu_button = wait.until(EC.element_to_be_clickable((By.ID, "react-burger-menu-btn")))
    menu_button.click()

    logout_button = wait.until(EC.element_to_be_clickable((By.ID, "logout_sidebar_link")))
    logout_button.click()

    driver.get("https://www.saucedemo.com/inventory.html")

    assert driver.current_url == "https://www.saucedemo.com/"
