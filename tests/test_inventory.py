"""Tests for the Sauce Demo inventory (products) page."""

from pages.inventory_page import InventoryPage


def test_open_page(driver):
    """Verify that the inventory page loads and displays at least one product."""
    inventory_page = InventoryPage(driver)
    inventory_page.load()

    assert "inventory.html" in driver.current_url
    assert inventory_page.get_item_names(), "Inventory page should list at least one item"
