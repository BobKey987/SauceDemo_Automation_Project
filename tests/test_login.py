import pytest
from pages.login_page import LoginPage

#Positive Tests
def test_login_valid_credentials(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    assert "inventory.html" in driver.current_url

#Negative Tests
@pytest.mark.parametrize(
    "username, password",
    [
        ("invalid_user", "secret_sauce"),
        ("standard_user", "invalid_password"),
        ("", "secret_sauce"),
        ("standard_user", ""),
        ("locked_out_user", "secret_sauce"),
        ("", "")
    ]
    )
def test_login_invalid_credentials(driver, username, password):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(username, password)

    assert login_page.get_error_message() != ""
