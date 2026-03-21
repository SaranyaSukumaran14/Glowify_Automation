from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class RegistrationPage(BasePage):

    profile_icon = (By.XPATH, "//a[@class='icon-circle']")
    signup_btn = (By.XPATH, "//a[text()='Signup']")

    name_input = (By.ID, "name")
    email_input = (By.ID, "email")
    password_input = (By.ID, "password")

    register_btn = (By.XPATH, "//button[text()='Register']")

    def click_register(self):
        # Opens signup page
        self.driver.find_element(*self.profile_icon).click()
        self.driver.find_element(*self.signup_btn).click()

    def enter_name(self, name):
        self.driver.find_element(*self.name_input).send_keys(name)

    def enter_email(self, email):
        self.driver.find_element(*self.email_input).send_keys(email)

    def enter_password(self, password):
        self.driver.find_element(*self.password_input).send_keys(password)

    def click_submit(self):
        self.driver.find_element(*self.register_btn).click()