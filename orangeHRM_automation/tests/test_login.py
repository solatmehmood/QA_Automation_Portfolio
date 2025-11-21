from orangeHRM_automation.pages.Loginpage import LoginPage

# =====================================================
# Test Case: Login with Valid Credentials
# Steps:
# 1. Navigate to login page
# 2. Enter valid username and password
# 3. Assert that dashboard is visible (login successful)
# =====================================================
def test_login_with_valid_credentials(browser_setup):
    login_page = LoginPage(browser_setup)

    # Step 1: Navigate to login page
    login_page.navigate_to_login_page()

    # Step 2: Enter correct username & password
    login_page.login("Admin", "admin123")

    # Step 3: Assert login success
    assert login_page.is_logged_in(), "Login Failed: Dashboard not visible"


# =====================================================
# Test Case: Login with Invalid Credentials
# Steps:
# 1. Navigate to login page
# 2. Enter valid username and invalid password
# 3. Assert error message is visible (login failed)
# =====================================================
def test_login_with_invalid_credentials(browser_setup):
    login_page = LoginPage(browser_setup)

    # Step 1: Navigate to login page
    login_page.navigate_to_login_page()

    # Step 2: Enter wrong password
    login_page.login("Admin", "admin")

    # Step 3: Assert login failure
    assert login_page.is_login_failed(), "Error message not displayed for invalid credentials"


# =====================================================
# Test Case: Login with Empty Credentials
# Steps:
# 1. Navigate to login page
# 2. Leave username & password empty
# 3. Assert required field validation appears
# =====================================================
def test_login_with_empty(browser_setup):
    login_page = LoginPage(browser_setup)

    # Step 1: Navigate to login page
    login_page.navigate_to_login_page()

    # Step 2: Leave both fields blank
    login_page.login("", "")

    # Step 3: Assert validation message
    assert login_page.is_required_field_validate(), \
        "Required field validation not shown for empty credentials"


# =====================================================
# Test Case: Logout Successfully
# Steps:
# 1. Navigate to login page
# 2. Login with valid credentials
# 3. Click logout
# 4. Assert login page is visible again
# =====================================================
def test_logout_successfully(browser_setup):
    login_page = LoginPage(browser_setup)

    # Step 1: Navigate to login page
    login_page.navigate_to_login_page()

    # Step 2: Login with correct credentials
    login_page.login("Admin", "admin123")

    # Step 3: Perform logout
    login_page.logout()

    # Quick UI verification: Login heading is present
    assert login_page.login_page_text, "Logout Failed: Login page text not found"

    # Step 4: Assert logout success
    assert login_page.is_logged_out(), "Logout Failed: User is not redirected to Login page"
