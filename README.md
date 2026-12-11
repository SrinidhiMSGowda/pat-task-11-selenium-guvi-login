# Task 11: Selenium login on guvi.in
Doc: https://docs.google.com/document/d/1cj8sTbrZOsv7oczsvu3Nx-Fm-GyVeII3euPSq8dWtYg/edit

Automation steps: open https://www.guvi.in/, click **Login** (it should go to https://www.guvi.in/sign-in/), log in with your own account, then close the browser.

pytest HTML report with positive and negative tests for:
- The Login button URL is `https://www.guvi.in/sign-in/`
- The username and password fields are visible and enabled
- The submit button works

Remove your credentials from the code before you push.

## Setup & run
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest            # writes reports/report.html
```

## Rules (from the task doc)
- [ ] `.py` files with proper function names and comments
- [ ] pytest HTML report generated (`reports/report.html`)
- [ ] No real credentials committed (use `.env`)
- [ ] Pushed to GitHub, repo URL pasted in the Zen portal
