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
def browser_context(browser):
    """Create an isolated context using the browser selected by --browser."""
    context = browser.new_context(no_viewport=True)
    yield context
    context.close()


@pytest.fixture(scope="class")
def page(browser_context, base_url):
    page = browser_context.new_page()
    page.goto(base_url)
    yield page
    page.close()
