"""Task 11 - open guvi.in, click Login, sign in, close the browser.

Credentials come from .env (GUVI_EMAIL / GUVI_PASSWORD) - never commit them.
Run:  python main.py
"""
from selenium import webdriver

import config
from pages.home_page import HomePage
from pages.sign_in_page import SignInPage


def main():
    """Run the automation end to end."""
    driver = webdriver.Chrome()
    try:
        HomePage(driver).load().go_to_login()
        sign_in = SignInPage(driver)
        print("Sign-in URL:", sign_in.current_url)
        sign_in.login(config.get("GUVI_EMAIL"), config.get("GUVI_PASSWORD"))
        print("Logged in:", sign_in.is_logged_in())
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
