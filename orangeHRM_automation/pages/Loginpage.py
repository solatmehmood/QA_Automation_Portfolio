from playwright.sync_api import sync_playwright, Page


class LoginPage:
    def __init__(self, page:Page):
        self.page=page

        # Get the form fields
        self.username_input=page.locator("input[name='username']")
        self.password_input=page.locator("input[name='password']")

        # Get the login button
        self.login_button=page.locator("//button[@type='submit']")

        self.error_msg=page.locator('//p[@class="oxd-text oxd-text--p oxd-alert-content-text"]')
        self.dashboard=page.locator("//h6[text()='Dashboard']")
        self.required_field_validation_msg=page.locator("//div[@class='orangehrm-login-slot-wrapper']//div[1]//div[1]//span[1]")

    # Navigate to Login page and fill the form
    def navigate_to_login_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    def login(self,username,password):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    # Check the success message or exception
    def is_logged_in(self):
        try:
            self.dashboard.wait_for(timeout=5000)
            return True
        except:
            return False

    def is_login_failed(self):
        try:
            self.error_msg.wait_for(timeout=3000)
            return True
        except:
            return False

    def is_required_field_validate(self):
        try:
            self.required_field_validation_msg.wait_for(timeout=3000)
            return True
        except:
            return False


