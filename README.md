# Task 11: Selenium login on guvi.in
Doc: https://docs.google.com/document/d/1cj8sTbrZOsv7oczsvu3Nx-Fm-GyVeII3euPSq8dWtYg/edit

Automation steps: open https://www.guvi.in/, click **Login** (it should go to https://www.guvi.in/sign-in/), log in with your own account, then close the browser.

pytest HTML report with positive and negative tests for:
- The Login button URL is `https://www.guvi.in/sign-in/`
- The username and password fields are visible and enabled
- The submit button works

Remove your credentials from the code before you push.

## Project structure
```
.env.example
.gitignore
config.py
conftest.py
main.py
pages/base_page.py
pages/home_page.py
pages/sign_in_page.py
pytest.ini
requirements.txt
tests/test_task11.py
```

## Setup & run
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # if the project uses credentials - fill it in
python main.py
pytest                             # reports/report.html
```

## Notes
- Put your own GUVI login in `.env` (`GUVI_EMAIL`, `GUVI_PASSWORD`). The valid-login test is skipped when they are missing.
- guvi.in has reCAPTCHA on sign-in; if it challenges the automated browser, the valid-login test can fail - run with the browser visible.
- **Remove your credentials** before pushing (`.env` is already git-ignored).
