"""Base page object providing shared WebDriver helpers for all page classes."""

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    """Common WebDriver utilities inherited by every page object."""

    DEFAULT_TIMEOUT = 10

    def __init__(self, driver):
        """Store the WebDriver instance for use by all page methods."""
        self.driver = driver

    def open_url(self, url):
        """Navigate the browser to the given URL."""
        self.driver.get(url)

    def find(self, locator, timeout=DEFAULT_TIMEOUT):
        """Wait until the element identified by locator is visible and return it."""
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def click(self, locator):
        """Wait for the element to be visible, then click it."""
        self.find(locator).click()

    def type(self, locator, text):
        """Clear the element identified by locator and type text into it."""
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def is_element_visible(self, locator, timeout=3):
        """Return True if the element is visible within timeout, False otherwise."""
        try:
            return self.find(locator, timeout).is_displayed()
        except Exception:
            return False

    def wait_for_url_contains(self, fragment, timeout=DEFAULT_TIMEOUT):
        """Block until the current URL contains fragment or timeout elapses."""
        return WebDriverWait(self.driver, timeout).until(
            EC.url_contains(fragment)
        )
