from pathlib import Path
import os
import pytest
from selenium import webdriver

from checkout_page import CheckoutPage


@pytest.fixture
def browser():
    options = webdriver.ChromeOptions()
    headless = os.getenv("HEADLESS", "false").lower() == "true"
    if headless:
        options.add_argument("--headless=new")

    driver = webdriver.Chrome(options=options)
    try:
        yield driver
    finally:
        driver.quit()


@pytest.fixture
def checkout(browser):
    page = Path(__file__).parent / "checkout.html"
    browser.get(page.resolve().as_uri())
    return CheckoutPage(browser)
