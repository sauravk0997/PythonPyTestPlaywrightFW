# PythonPyTestPlaywrightFW

Python UI automation framework using Playwright, Pytest and the Page Object Model.

## Framework walkthrough

- `conftest.py`: loads local environment variables and provides shared browser-context and page fixtures. The browser comes from pytest-playwright, selected using `--browser`.
- `pytest.ini`: controls test discovery, logging, markers, retry behavior, parallel execution and HTML/Allure reporting.
- `pages/`: Page Object Model classes; each class encapsulates page locators and user actions.
- `tests/`: end-to-end scenarios that compose page objects into workflows.
- `utilities/`: shared helpers for configuration, Excel/JSON data, logging, paths and browser actions.
- `testData/`: non-secret test data.
- `Exceptions/`: framework-specific exception classes.
- `reports/` and `log/`: generated reports and logs.

## Setup

Python 3.12 is used in CI.

```bash
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
playwright install chromium firefox webkit
cp .env.example .env
```

Edit the local `.env` file with your application credentials. It is excluded from Git.

## Environment variables

| Variable | Purpose |
| --- | --- |
| BASE_URL | Application base URL |
| TEST_USERNAME | One login username |
| TEST_USERNAMES | Optional comma-separated list of usernames for data-driven login tests |
| TEST_PASSWORD | Password shared by the configured test users |

For GitHub Actions, add repository secrets named `BASE_URL`, `TEST_USERNAME` (or `TEST_USERNAMES`) and `TEST_PASSWORD`.

## Run tests

```bash
# Chromium is the default
pytest

# Select a browser
pytest --browser=chromium
pytest --browser=firefox
pytest --browser=webkit

# Select suites
pytest -m smoke
pytest -m regression

# Debug locally without xdist workers
pytest -n 0 --browser=chromium
```

The same test cases and page objects run on Chromium, Firefox and WebKit. No browser-specific test code is required.

## CI and scheduled regression

- `.github/workflows/ci.yml` runs on pushes, pull requests and manual dispatch. A matrix runs the suite independently on Chromium, Firefox and WebKit.
- `.github/workflows/nightly-regression.yml` runs the regression suite daily at 02:30 UTC (08:00 India Standard Time), and supports manual dispatch.

GitHub scheduled workflows run from the default branch. Merge this feature branch into the default branch to activate the nightly schedule. Add the repository Actions secrets before running workflows.

## Security

The JSON login dataset contains usernames only; passwords are read from environment variables. The local `.env` and environment-specific files are ignored by Git. A committed credential remains in Git history even after a file is edited or deleted. Rotate any real credentials that were previously pushed and clean Git history if needed.
