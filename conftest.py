"""Pytest configuration: browser fixture and CLI option for selecting browsers."""

import platform

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager


def pytest_addoption(parser):
    """Register the --browser CLI option."""
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help=(
            "Which browser to run tests on. Choose one browser from '"
            "chrome', 'edge', 'firefox' or 'safari' (macOS) only, or choose 'all' to run tests on all supported browsers."
        ),
    )


def pytest_generate_tests(metafunc):
    """Parametrize the driver fixture based on the --browser option."""
    if "driver" in metafunc.fixturenames:
        browser_opt = metafunc.config.getoption("--browser")
        if browser_opt == "all":
            browsers = ["chrome", "edge", "firefox", "safari"]
        elif browser_opt in ["chrome", "edge", "firefox", "safari"]:
            browsers = [browser_opt]
        else:
            raise pytest.UsageError(
                f"{browser_opt} is an invalid choice. Use pytest --help and look for 'custom options' to find --browser usage."
            )
        metafunc.parametrize("driver", browsers, indirect=True)


@pytest.fixture
def driver(request):
    """Yield a configured WebDriver instance and quit it after the test."""
    browser = request.param

    if browser == "safari" and platform.system() != "Darwin":
        pytest.skip("Safari is only supported on macOS")

    if browser == "chrome":
        options = webdriver.ChromeOptions()
        # Suppress Chrome's password-manager save prompts and breach warnings,
        # which would otherwise block test execution on saucedemo.com.
        options.add_argument("--deny-permission-prompts")
        options.add_argument("--disable-features=PrivacySandboxSettings4")
        options.add_argument("--disable-notifications")
        options.add_argument("--noerrdialogs")
        options.add_argument("--disable-save-password-bubble")
        options.add_argument("--guest")
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)
    elif browser == "edge":
        options = webdriver.EdgeOptions()
        # Edge (Chromium-based) shares the same password-manager prompt behaviour.
        options.add_experimental_option("prefs", {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
        })
        service = EdgeService(EdgeChromiumDriverManager().install())
        driver = webdriver.Edge(service=service, options=options)
    elif browser == "firefox":
        options = webdriver.FirefoxOptions()
        options.set_preference("signon.rememberSignons", False)
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=options)
    elif browser == "safari":
        driver = webdriver.Safari()
    else:
        raise pytest.UsageError(f"Unsupported browser: {browser}")

    yield driver
    driver.quit()
