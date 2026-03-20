from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class CheckoutPage(BasePage):

    
    first = (By.XPATH, "//input[@name='first_name']")
    last = (By.XPATH, "//input[@name='last_name']")
    phone = (By.XPATH, "//input[@name='mobile']")
    address = (By.XPATH, "//input[@name='address']")
    city = (By.XPATH, "//input[@name='city']")
    state = (By.XPATH, "//input[@name='state']")
    pincode = (By.XPATH, "//input[@name='pincode']")

    
    shipping = (By.XPATH, "(//input[@type='radio'])[1]")
    place_order = (By.XPATH, "//span[contains(.,'Place Order')]")


    def fill_shipping(self, data):

        self.wait.until(EC.visibility_of_element_located(self.first))

        self.driver.execute_script("window.scrollBy(0,300)")

        self.send_keys(self.first, data.FIRST_NAME)
        self.send_keys(self.last, data.LAST_NAME)
        self.send_keys(self.phone, data.PHONE)
        self.send_keys(self.address, data.ADDRESS)
        self.send_keys(self.city, data.CITY)
        self.send_keys(self.state, data.STATE)
        self.send_keys(self.pincode, data.PINCODE)



    def select_shipping(self):

        self.wait.until(EC.element_to_be_clickable(self.shipping))
        self.click(self.shipping)

    

    def place_order_click(self):

        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")

        self.wait.until(EC.element_to_be_clickable(self.place_order))
        self.click(self.place_order)