"""Page object for the Sauce Demo cart and checkout flow."""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Encapsulates interactions with the cart and checkout pages at saucedemo.com."""

    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    FINISH_BUTTON = (By.ID, "finish")
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")
    CHECKOUT_OVERVIEW = (By.CLASS_NAME, "title")

    def __init__(self, driver):
        """Initialise the page object with the shared WebDriver instance."""
        super().__init__(driver)

    def open_cart(self):
        """Click the shopping cart icon to navigate to the cart page."""
        self.click(self.CART_ICON)

    def start_checkout(self):
        """Click the Checkout button on the cart page."""
        self.click(self.CHECKOUT_BUTTON)

    def fill_information(self, first_name, last_name, postal_code):
        """Enter shipping information on the checkout step-one form."""
        self.type(self.FIRST_NAME, first_name)
        self.type(self.LAST_NAME, last_name)
        self.type(self.POSTAL_CODE, postal_code)

    def continue_checkout(self):
        """Click Continue to advance from the information form to the order overview."""
        self.click(self.CONTINUE_BUTTON)

    def finish_checkout(self):
        """Click Finish to submit the order."""
        self.click(self.FINISH_BUTTON)

    def is_order_complete(self):
        """Return True if the order-complete confirmation header is visible."""
        return self.is_element_visible(self.COMPLETE_HEADER)
