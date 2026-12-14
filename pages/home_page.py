"""guvi.in home page."""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class HomePage(BasePage):
    """Page object for https://www.guvi.in/."""

    URL = "https://www.guvi.in/"
    LOGIN_BUTTON = (By.ID, "login-btn")

    def load(self):
        """Open the home page and wait for the Login button."""
        self.open(self.URL)
        self.find(self.LOGIN_BUTTON)
        return self

    def go_to_login(self):
        """Click Login and wait for the sign-in page."""
        self.click(self.LOGIN_BUTTON)
        self.wait_for_url_contains("sign-in")
