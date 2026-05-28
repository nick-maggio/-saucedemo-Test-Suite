"""Tests for the Sauce Demo login page."""

from pages.login_page import LoginPage


def test_open_page(driver):
    """Verify that loading the login page displays the Swag Labs title."""
    login_page = LoginPage(driver)
    login_page.load()

    assert "saucedemo" in driver.current_url and "inventory" not in driver.current_url and "cart" not in driver.current_url


def test_login_correct(driver):
    """Verify that valid credentials redirect the user to the inventory page."""
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login("standard_user", "secret_sauce")

    assert "inventory" in driver.current_url


def test_login_incorrect(driver):
    """Verify that invalid credentials display the error banner."""
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login("incorrect_user", "nil_password")

    assert login_page.is_error_displayed()


def test_dismiss_incorrect_error(driver):
    """Verify that the error banner can be dismissed after a failed login."""
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login("incorrect_user", "nil_password")

    assert login_page.is_error_displayed()

    login_page.dismiss_error()

    assert not login_page.is_error_displayed()


def test_login_second_attempt(driver):
    """Verify that a user can successfully log in after a previous failed attempt."""
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login("IwillTryAgain", "nil_password")

    assert login_page.is_error_displayed()

    login_page.clear_fields()
    login_page.login("standard_user", "secret_sauce")

    assert "inventory" in driver.current_url
