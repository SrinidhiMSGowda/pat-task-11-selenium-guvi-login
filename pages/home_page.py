"""guvi.in home page."""
from selenium.webdriver.common.by import By  # noqa: F401
from pages.base_page import BasePage


class HomePage(BasePage):
    """guvi.in home page."""

    LOGIN_BUTTON = None  # TODO: (By.XPATH, '...')

    def go_to_login(self):
        """Click Login."""
        raise NotImplementedError
