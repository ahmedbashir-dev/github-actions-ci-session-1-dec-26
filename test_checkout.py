import time
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from checkout_page import CheckoutPage


def test_checkout():
    driver = webdriver.Chrome()
    try:
        page = Path(__file__).parent / "checkout.html"
        driver.get(page.resolve().as_uri())
        checkout = CheckoutPage(driver)
        checkout.place_order()
        assert checkout.status() == "Order confirmed"
    finally:
        driver.quit()


def test_initial_checkout_state():
    driver = webdriver.Chrome()
    try:
        page = Path(__file__).parent / "checkout.html"
        driver.get(page.resolve().as_uri())
        checkout = CheckoutPage(driver)
        assert checkout.status().lower() == "ready to order"
    finally:
        driver.quit()


