import time
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from checkout_page import CheckoutPage


def test_checkout(browser, checkout):
    checkout.place_order()
    checkout.take_screenshot("checkout.png")
    assert checkout.status() == "Order confirmed"


def test_initial_checkout_state(browser, checkout):
    assert checkout.status().lower() == "ready to order"
