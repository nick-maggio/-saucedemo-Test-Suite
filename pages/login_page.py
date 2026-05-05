"""Page object for the Sauce Demo login page."""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    """Encapsulates interactions with the login page at saucedemo.com."""

    URL = "https://www.saucedemo.com/"
    USERNAME_FIELD = (By.ID, "user-name")
    PASSWORD_FIELD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_BANNER = (By.CSS_SELECTOR, "[data-test='error']")
    ERROR_DISMISS = (By.CSS_SELECTOR, "[data-test='error-button']")

    def __init__(self, driver):
        """Initialise the page object with the shared WebDriver instance."""
        super().__init__(driver)

    def load(self):
        """Navigate to the login page URL and wait for the login form to be ready."""
        self.open_url(self.URL)
        self.find(self.LOGIN_BUTTON)

    def login(self, username, password):
        """Enter credentials and submit the login form."""
        self.type(self.USERNAME_FIELD, username)
        self.type(self.PASSWORD_FIELD, password)
        self.click(self.LOGIN_BUTTON)

    def is_error_displayed(self):
        """Return True if the error banner is currently visible."""
        return self.is_element_visible(self.ERROR_BANNER, timeout=3)

    def dismiss_error(self):
        """Click the error banner's dismiss button."""
        self.click(self.ERROR_DISMISS)

    def clear_fields(self):
        """Clear both the username and password input fields."""
        self.find(self.USERNAME_FIELD).clear()
        self.find(self.PASSWORD_FIELD).clear()
