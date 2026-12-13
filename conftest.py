import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--start-maximized")  # Start the browser maximized
    options.add_argument("--incognito")

    # Disable password leak detection
    options.add_argument("--disable-features=PasswordLeakDetection")


    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(5)  # Set an implicit wait time of 5 seconds

    yield browser
    
    browser.quit()  # Close the browser after the test session is complete
