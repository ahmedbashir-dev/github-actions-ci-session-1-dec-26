from pathlib import Path
import os
import re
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


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        browser = item.funcargs.get("browser")
        if browser is None:
            return
        try:
            screenshot_dir = Path("screenshots")
            screenshot_dir.mkdir(exist_ok=True)
            test_name = re.sub(r"[^a-zA-Z0-9_-]", "_", item.nodeid)
            screenshot_path = screenshot_dir / f"{test_name}.png"
            if browser.save_screenshot(str(screenshot_path)):
                print(f"Screenshot Saved: {screenshot_path}")
            else:
                print("Screenshot could not be saved")
        except Exception as error:
            print(f"Screenshot capture failed: ${error}")

