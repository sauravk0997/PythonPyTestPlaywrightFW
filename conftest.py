import os
from pathlib import Path

import pytest
from dotenv import load_dotenv

# Load local secrets before pytest collects tests (parameter data may read them).
PROJECT_ROOT = Path(__file__).resolve().parent
load_dotenv(PROJECT_ROOT / ".env")


def pytest_configure(config):
    """Allow BASE_URL from the environment to override pytest-playwright's default."""
    base_url = os.getenv("BASE_URL")
    if base_url:
        config.option.base_url = base_url


@pytest.fixture(scope="class")
def browser_context(playwright, request):
    """Launch the browser selected by --browser and create an isolated context."""
    browser_name = request.config.getoption("browser")

    if browser_name == "chromium":
        browser = playwright.chromium.launch(
            headless=False,
            slow_mo=1000,
            args=["--start-maximized"]
        )

    elif browser_name == "firefox":
        browser = playwright.firefox.launch(
            headless=False,
            slow_mo=1000
        )

    elif browser_name == "webkit":
        browser = playwright.webkit.launch(
            headless=False,
            slow_mo=1000
        )

    else:
        raise ValueError(f"Unsupported browser: {browser_name}")

    context = browser.new_context(no_viewport=True)

    yield context

    context.close()
    browser.close()


@pytest.fixture(scope="class")
def page(browser_context, base_url):
    page = browser_context.new_page()
    page.goto(base_url)
    yield page
    page.close()
