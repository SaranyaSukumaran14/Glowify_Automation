from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):

    cart_icon = (By.XPATH, "//a[contains(@href,'cart')]")
    checkout_btn = (By.XPATH, "//span[contains(.,'Proceed to Checkout')]")

    def open_cart(self):
        self.click(self.cart_icon)

    def proceed_checkout(self):

        element = self.driver.find_element(*self.checkout_btn)

        element.click()
        element.click()