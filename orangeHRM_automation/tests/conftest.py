import time

from playwright.sync_api import sync_playwright
import pytest
from orangeHRM_automation.pages.Loginpage import LoginPage


# -----------------------------
# Fixture: page
# Starts Playwright, opens browser and returns a page object
# Cleanup after test
# -----------------------------
@pytest.fixture(scope="function")
def browser_setup():
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=False)
    page = browser.new_page()
    page.context.clear_cookies()

    yield page  # return page object to the test

    browser.close()
    playwright.stop()


# -----------------------------
# Fixture: login_page
# Returns a LoginPage object already logged in
# Uses the 'page' fixture
# -----------------------------
@pytest.fixture(scope="function")
def login_fixture(page):
    login_page_obj = LoginPage(page)
    login_page_obj.navigate_to_login_page()
    login_page_obj.login("Admin", "admin123")
    time.sleep(6)

    yield login_page_obj
