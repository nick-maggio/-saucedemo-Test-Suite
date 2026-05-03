from pages.login_page import LoginPage
from pages.login_page import By
from selenium.webdriver.common.keys import Keys
import time


def test_open_page(driver):
  login_page = LoginPage(driver)
  login_page.load()

  assert "Swag Labs" in driver.title
  
def test_login_correct(driver):
  login_page = LoginPage(driver)
  login_page.load()
  login_page.login("standard_user", "secret_sauce")

  assert "inventory" in driver.current_url

def test_login_incorrect(driver):
  login_page = LoginPage(driver)
  login_page.load()
  login_page.login("incorrect_user", "nil_password")
  
  assert login_page.is_error_displayed() and login_page.driver.current_url == "https://www.saucedemo.com/" or login_page.driver.current_url == "https://www.saucedemo.com"

def test_dismiss_incorrect_error(driver):
  login_page = LoginPage(driver)
  login_page.load()
  login_page.login("incorrect_user", "nil_password")

  assert login_page.is_error_displayed()

  login_page.dismiss_error()
  
  assert not login_page.is_error_displayed()

def test_login_second_attempt(driver):
  login_page = LoginPage(driver)
  login_page.load()
  login_page.login("IwillTryAgain", "nil_password")
  time.sleep(2)
  login_page.username_field.send_keys(Keys.CONTROL + "a")
  login_page.username_field.send_keys(Keys.DELETE)
  login_page.password_field.send_keys(Keys.CONTROL + "a")
  login_page.password_field.send_keys(Keys.DELETE)
  time.sleep(2)
  login_page.login("standard_user", "secret_sauce")
  time.sleep(8)

  assert "inventory" in driver.current_url