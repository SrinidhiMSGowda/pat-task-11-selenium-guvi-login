"""guvi.in sign-in page."""
from selenium.webdriver.common.by import By  # noqa: F401
from pages.base_page import BasePage


class SignInPage(BasePage):
    """guvi.in sign-in page."""

    EMAIL_INPUT = None  # TODO: (By.XPATH, '...')
    PASSWORD_INPUT = None  # TODO: (By.XPATH, '...')
    SUBMIT_BUTTON = None  # TODO: (By.XPATH, '...')

    def login(self, email, password):
        """Log in."""
        raise NotImplementedError
