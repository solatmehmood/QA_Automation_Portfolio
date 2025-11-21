from playwright.sync_api import sync_playwright, Page


class LoginPage:
    def __init__(self, page: Page):
        """
        Initialize LoginPage with all required locators.
        :param page: Playwright Page object
        """
        self.page = page

        # --------------------------
        # Form input fields
        # --------------------------
        self.username_input = page.locator("input[name='username']")
        self.password_input = page.locator("input[name='password']")

        # Login submit button
        self.login_button = page.locator("//button[@type='submit']")

        # --------------------------
        # Validation & UI elements
        # --------------------------
        # Login failed (invalid credentials) message
        self.error_msg = page.locator(
            '//p[@class="oxd-text oxd-text--p oxd-alert-content-text"]'
        )

        # Dashboard heading (visible only after successful login)
        self.dashboard = page.locator("//h6[text()='Dashboard']")

        # Required-field validation message (if fields are empty)
        self.required_field_validation_msg = page.locator(
            "//div[@class='orangehrm-login-slot-wrapper']//div[1]//div[1]//span[1]"
        )

        # Logout dropdown and logout button
        self.logout_dropdown = page.locator("//i[@class='oxd-icon bi-caret-down-fill oxd-userdropdown-icon']")
        self.logout_button = page.locator("//a[normalize-space()='Logout']")

        # Login page heading (used to confirm logout)
        self.login_page_text = page.locator("//h5[normalize-space()='Login']")

    # ------------------------------------
    # Page navigation
    # ------------------------------------
    def navigate_to_login_page(self):
        """Navigate to the OrangeHRM login page."""
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    # ------------------------------------
    # Login process
    # ------------------------------------
    def login(self, username, password):
        """
        Fill username & password and click the login button.
        :param username: Login username
        :param password: Login password
        """
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    # ------------------------------------
    # Login verification helpers
    # ------------------------------------
    def is_logged_in(self):
        """
        Check if the user successfully logged in by waiting for the dashboard.
        :return: True if dashboard appears, else False
        """
        try:
            self.dashboard.wait_for(timeout=5000)
            return True
        except:
            return False

    def is_login_failed(self):
        """
        Check if login failed by waiting for the error message.
        :return: True if error message appears, else False
        """
        try:
            self.error_msg.wait_for(timeout=3000)
            return True
        except:
            return False

    def is_required_field_validate(self):
        """
        Check if the 'required field' validation message is shown.
        :return: True if validation message is visible, else False
        """
        try:
            self.required_field_validation_msg.wait_for(timeout=3000)
            return True
        except:
            return False

    # ------------------------------------
    # Logout functionality
    # ------------------------------------
    def logout(self):
        """Perform logout from the application."""
        self.logout_dropdown.click()
        self.logout_button.click()

    def is_logged_out(self):
        """
        Check if user is redirected back to the login page.
        :return: True if login heading appears, else False
        """
        try:
            self.login_page_text.wait_for(timeout=3000)
            return True
        except:
            return False
