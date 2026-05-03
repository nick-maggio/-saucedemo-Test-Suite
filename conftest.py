import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# These are needed to check user operating system compatibility with Safari browser
import platform
import sys

def pytest_addoption(parser):
  parser.addoption("--browser", action="store", default="chrome", help="Which browser to run tests on. Choose 1 browser from 'chrome' 'edge' 'firefox' or 'safari' (macOS) only, or choose 'all' to run tests on all browsers. Usage example: 'pytest --browser=chrome' or 'pytest --browser=all'")


def pytest_generate_tests(metafunc):
  if "driver" in metafunc.fixturenames:
    browser_opt = metafunc.config.getoption("--browser")
    if browser_opt == "all":
        browsers = ["chrome", "edge", "firefox", "safari"]
    elif browser_opt == "chrome" or browser_opt == "edge" or browser_opt == "firefox" or browser_opt == "safari":
        browsers = [browser_opt]
    else:
      raise pytest.UsageError(browser_opt + " is an invalid choice. Use pytest --help and look for 'custom options' to find --browser usage.")
    metafunc.parametrize("driver", browsers, indirect=True)

@pytest.fixture
def driver(request):
  browser = request.param

  if browser == "all":
    browser = request.param
    if browser == "safari" and platform.system() != "Darwin":
      pytest.skip("Safari is only supported on macOS")  

  if browser == "chrome":
    driver = webdriver.Chrome()
  elif browser == "edge":
    driver = webdriver.Edge()
  elif browser == "firefox":
    driver = webdriver.Firefox()
  elif browser == "safari":
    if platform.system() != "Darwin":
      pytest.skip("Safari is only supported on macOS")
    driver = webdriver.Safari()


  yield driver
  driver.quit()