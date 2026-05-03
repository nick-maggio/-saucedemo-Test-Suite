from pages.login_page import LoginPage
from pages.login_page import By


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
  
  assert login_page.is_error_displayed()

def test_dismiss_incorrect_error(driver):
  login_page = LoginPage(driver)
  login_page.load()
  login_page.login("incorrect_user", "nil_password")

  assert login_page.is_error_displayed

  login_page.dismiss_error
  
  assert login_page.is_error_displayed