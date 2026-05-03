import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

def pytest_addoption(parser):
  parser.addoption("--browser", action="store", default="chrome")


@pytest.fixture(params=["chrome", "edge"])
def driver(request):
  browser = request.config.getoption("--browser")

  if browser == "all":
    browser = request.param
  
  if browser == "chrome":
    driver = webdriver.Chrome()
  elif browser == "edge":
    driver = webdriver.Edge()


  yield driver
  driver.quit()