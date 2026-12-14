"""guvi.in sign-in page."""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class SignInPage(BasePage):
    """Page object for https://www.guvi.in/sign-in/."""

    URL = "https://www.guvi.in/sign-in/"
    EMAIL_INPUT = (By.ID, "email")
    PASSWORD_INPUT = (By.ID, "password")
    SUBMIT_BUTTON = (By.ID, "login-btn")
    ERROR_MESSAGE = (By.XPATH, "//*[contains(@class,'invalid-feedback') or "
                               "contains(@class,'error')][normalize-space()]")

    def login(self, email, password):
        """Fill in the credentials and submit."""
        self.type(self.EMAIL_INPUT, email)
        self.type(self.PASSWORD_INPUT, password)
        self.click(self.SUBMIT_BUTTON)

    def is_logged_in(self, timeout=20):
        """True once the browser has left the sign-in page."""
        self.wait_for_url_contains("/courses", timeout)
        return "sign-in" not in self.current_url
