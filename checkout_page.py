from selenium.webdriver.common.by import By


class CheckoutPage:
    PLACE_ORDER_BUTTON = (By.ID, "place-order")
    STATUS_MESSAGE = (By.ID, "status")

    def __init__(self, driver):
        self.driver = driver

    def place_order(self):
        # (By.ID, "place-order")
        # By.ID, "place-order"
        self.driver.find_element(*self.PLACE_ORDER_BUTTON).click()

    def status(self):
        return self.driver.find_element(*self.STATUS_MESSAGE).text

    def take_screenshot(self, filename):
        self.driver.save_screenshot(filename)
