from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
  URL = "https://saucedemo.com/"

  def __init__(self, driver):
    self.driver = driver

  def load(self):
    self.driver.get(self.URL)

  def login(self, username, password):
    self.driver.find_element(By.ID, "user-name").send_keys(username)
    self.driver.find_element(By.ID, "password").send_keys(password)
    self.driver.find_element(By.ID, "login-button").click()
  
  def is_error_displayed(self):
    error = self.driver.find_element(By.CSS_SELECTOR, "[data-test = 'error']")
    return error.is_displayed()
  
  def dismiss_error(self):
    self.driver.find_element(By.CSS_SELECTOR, "[data-test='error-button']").click()