from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import time

class LoginPage(BasePage):

    profile_icon = (By.XPATH, "//a[@class='icon-circle']")
    email = (By.NAME, "email")
    password = (By.NAME, "password")
    login_btn = (By.XPATH, "//button[contains(text(),'Login')]")

    def login(self, email, password):

        self.click(self.profile_icon)

        self.send_keys(self.email, email)
        self.send_keys(self.password, password)

        self.click(self.login_btn)

        print("Handle 'Save Password' popup manually (10 seconds)...")
        time.sleep(10)