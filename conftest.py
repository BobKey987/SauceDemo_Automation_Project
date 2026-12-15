import pytest
import os
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--start-maximized")  # Start the browser maximized
    options.add_argument("--incognito")

    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(5)  # Set an implicit wait time of 5 seconds

    yield browser
    
    browser.quit()  # Close the browser after the test session is complete

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:

        driver = item.funcargs.get("driver")

        if driver:

            os.makedirs("screenshots", exist_ok=True)

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

            screenshot_path = f"screenshots/{item.name}_{timestamp}.png"

            driver.save_screenshot(screenshot_path)

            driver.save_screenshot(f"\nScreenshot saved: {screenshot_path}")
