from orangeHRM_automation.pages.Loginpage import LoginPage

# -----------------------------
# Test Case: Login with Valid Credentials
# Steps:
# 1. Navigate to login page
# 2. Enter valid username and password
# 3. Assert that dashboard is visible (login successful)
# -----------------------------
def test_login_with_valid_credentials(browser_setup):
    login_page = LoginPage(browser_setup)
    login_page.navigate_to_login_page()  # Navigate to login page
    login_page.login("Admin", "admin123")  # Enter valid credentials
    # Assert login success
    assert login_page.is_logged_in(), "Login Failed: Dashboard not visible"


# -----------------------------
# Test Case: Login with Invalid Credentials
# Steps:
# 1. Navigate to login page
# 2. Enter valid username and invalid password
# 3. Assert that error message is visible (login failed)
# -----------------------------
def test_login_with_invalid_credentials(browser_setup):
    login_page = LoginPage(browser_setup)
    login_page.navigate_to_login_page()  # Navigate to login page
    login_page.login("Admin", "admin")  # Enter invalid password
    # Assert login failure
    assert login_page.is_login_failed(), "Error message not appeared for invalid credentials"


# -----------------------------
# Test Case: Login with Empty Credentials
# Steps:
# 1. Navigate to login page
# 2. Leave username and password empty
# 3. Assert that error message is visible (login failed)
# -----------------------------
def test_login_with_empty(browser_setup):
    login_page = LoginPage(browser_setup)
    login_page.navigate_to_login_page()  # Navigate to login page
    login_page.login("", "")  # Leave fields empty
    # Assert login failure
    assert login_page.is_required_field_validate(), "Required field error message not appeared for empty credentials"

