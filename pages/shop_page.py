from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class ShopPage(BasePage):

    loreal_view = (By.XPATH, "//h5[contains(text(),'Loreal')]//following::button[1]")
    add_to_cart = (By.XPATH, "/html/body/div[3]/div/div/div[2]/div[2]/div[1]/div/div/button[1]/span")

    def open_loreal_product(self):

        self.driver.find_element(*self.loreal_view).click()

    def add_product(self):

        self.driver.find_element(*self.add_to_cart).click()