"""Task 11 - guvi.in login checks (positive and negative)."""
from urllib.parse import urlsplit

import pytest

import config
from pages.home_page import HomePage
from pages.sign_in_page import SignInPage

EMAIL = config.get("GUVI_EMAIL")
PASSWORD = config.get("GUVI_PASSWORD")
needs_credentials = pytest.mark.skipif(
    not (EMAIL and PASSWORD), reason="set GUVI_EMAIL / GUVI_PASSWORD in .env")


def base_url(url):
    """URL without its query string / fragment, e.g. ?sourceUrl=..."""
    parts = urlsplit(url)
    return f"{parts.scheme}://{parts.netloc}{parts.path}"


@pytest.fixture(name="sign_in")
def fixture_sign_in(driver):
    """Start on the home page and click Login."""
    HomePage(driver).load().go_to_login()
    return SignInPage(driver)


def test_login_button_url_positive(sign_in):
    """The Login button leads to https://www.guvi.in/sign-in/."""
    assert base_url(sign_in.current_url) == SignInPage.URL


def test_login_button_url_negative(sign_in):
    """The Login button does not stay on the home page."""
    assert base_url(sign_in.current_url) != HomePage.URL


def test_inputs_visible_and_enabled(sign_in):
    """Email and password inputs are visible and enabled."""
    for locator in (SignInPage.EMAIL_INPUT, SignInPage.PASSWORD_INPUT):
        field = sign_in.find(locator)
        assert field.is_displayed() and field.is_enabled()


def test_submit_button_visible_and_enabled(sign_in):
    """The submit button is visible and enabled."""
    button = sign_in.find(SignInPage.SUBMIT_BUTTON)
    assert button.is_displayed() and button.is_enabled()


@pytest.mark.login
@needs_credentials
def test_submit_valid_login(sign_in):
    """Submitting valid credentials leaves the sign-in page."""
    sign_in.login(EMAIL, PASSWORD)
    assert sign_in.is_logged_in()


@pytest.mark.login
def test_submit_invalid_login(sign_in):
    """Submitting a wrong password keeps the user on the sign-in page."""
    sign_in.login("not.a.user@example.com", "wrong-password-123")
    assert not sign_in.is_logged_in(timeout=8)
