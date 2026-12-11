import time
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By


def test_checkout():
    driver = webdriver.Chrome()
    try:
        page = Path(__file__).parent / "checkout.html"
        driver.get(page.resolve().as_uri())
        time.sleep(3)
        driver.find_element(By.ID, "place-order").click()

        time.sleep(3)

        actual_status = driver.find_element(By.ID,"status").text
        assert actual_status == "Order confirmed"
    finally:
        driver.quit()


