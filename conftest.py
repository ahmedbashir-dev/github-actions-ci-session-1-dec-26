from pathlib import Path

import pytest
from selenium import webdriver

from checkout_page import CheckoutPage


@pytest.fixture
def browser():
    driver = webdriver.Chrome()
    try:
        yield driver
    finally:
        driver.quit()


@pytest.fixture
def checkout(browser):
    page = Path(__file__).parent / "checkout.html"
    browser.get(page.resolve().as_uri())
    return CheckoutPage(browser)
