from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class HomePage(BasePage):

    about_us = (By.XPATH, "(//a[@class='nav-link'])[2]")
    shop_menu = (By.LINK_TEXT, "Shop")
    haircare = (By.XPATH, "(//span[@class='category-name'])[4]")

    def open_about(self):

        self.driver.find_element(*self.about_us).click()

    def open_haircare(self):

        self.driver.find_element(*self.shop_menu).click()
        self.driver.find_element(*self.haircare).click()