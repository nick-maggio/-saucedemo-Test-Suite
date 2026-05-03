from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException

class LoginPage:
  URL = "https://saucedemo.com/"



  def __init__(self, driver):
    self.driver = driver
    username_field = None
    password_field = None


  def load(self):
    self.driver.get(self.URL)
    self.username_field = self.driver.find_element(By.ID, "user-name")
    self.password_field = self.driver.find_element(By.ID, "password")

  def login(self, username, password):
    self.username_field.send_keys(username)
    self.password_field.send_keys(password)
    self.driver.find_element(By.ID, "login-button").click()
  
  def is_error_displayed(self):
    try:
        error = self.driver.find_element(By.CSS_SELECTOR, "[data-test='error']")
        return error.is_displayed()
    except NoSuchElementException:
        return False
  
  def dismiss_error(self):
    self.driver.find_element(By.CSS_SELECTOR, "[data-test='error-button']").click()

    