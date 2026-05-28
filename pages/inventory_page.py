"""Page object for the Sauce Demo inventory (products) page."""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.login_page import LoginPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


class InventoryPage(BasePage):
    """Encapsulates interactions with the inventory page at saucedemo.com."""

    URL = "https://www.saucedemo.com/inventory.html"
    INVENTORY_CONTAINER = (By.ID, "inventory_container")
    ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, ".inventory_item button")
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")

    def __init__(self, driver):
        """Initialise the page object with the shared WebDriver instance."""
        super().__init__(driver)

    def load(self):
        """Navigate to the inventory page, logging in first if redirected away."""
        if "inventory" not in self.driver.current_url and "cart" not in self.driver.current_url:
            login_page = LoginPage(self.driver)
            login_page.load()
            login_page.login("standard_user", "secret_sauce")
        else:
            self.open_url(self.URL)           
        self.find(self.INVENTORY_CONTAINER)

    def add_first_item_to_cart(self):
        """Click the Add-to-Cart button of the first inventory item."""
        self.click(self.ADD_TO_CART_BUTTON)

    def get_item_names(self):
        """Return a list of product name strings shown on the inventory page."""
        self.find(self.ITEM_NAMES)
        return [item.text for item in self.driver.find_elements(*self.ITEM_NAMES)]
