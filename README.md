# Demo Test Suite

This is a small Selenium + pytest demo suite for Sauce Demo.

## Setup

1. Create a virtual environment:

```powershell
python -m venv venv
```

2. Activate the environment:

```powershell
venv\Scripts\activate
```

3. Install dependencies:

```powershell
pip install -r requirements.txt
```

## Running tests

Run the default Chrome tests:

```powershell
pytest
```

Run a specific browser:

```powershell
pytest --browser=firefox
```

Run all supported browsers (Safari is skipped on non-macOS hosts):

```powershell
pytest --browser=all
```

## Project structure

- `pages/` — page objects for login, inventory, and checkout workflows
- `tests/` — pytest test cases
- `conftest.py` — browser fixture and test configuration
- `requirements.txt` — Python dependencies

## Notes

- The suite uses `webdriver-manager` to automatically download browser drivers.
- The tests target `https://www.saucedemo.com/`.
