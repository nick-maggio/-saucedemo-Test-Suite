"""Tests for the Sauce Demo cart and checkout flow."""

from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


def test_checkout_happy_path(driver):
    """Verify that a logged-in user can add an item, check out, and see the confirmation."""
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.add_first_item_to_cart()

    checkout_page = CheckoutPage(driver)
    checkout_page.open_cart()
    checkout_page.start_checkout()
    checkout_page.fill_information("John", "Doe", "90210")
    checkout_page.continue_checkout()
    checkout_page.finish_checkout()

    assert checkout_page.is_order_complete()
