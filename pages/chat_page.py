from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class ChatPage(BasePage):

    chat_icon = (By.XPATH,"/html/body/div[4]/img")
    chat_input = (By.ID,"chat-input")
    send_btn = (By.ID,"chat-send")

    def ask_question(self):

        self.driver.find_element(*self.chat_icon).click()

        self.driver.find_element(*self.chat_input).send_keys("Suggest best hair care product")

        self.driver.find_element(*self.send_btn).click()