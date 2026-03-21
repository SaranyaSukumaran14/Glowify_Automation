import time
from pages.registration_page import RegistrationPage


def test_user_registration(driver):

    reg = RegistrationPage(driver)

    
    reg.click_register()        
    reg.enter_name("Advaiya")
    reg.enter_email("advaiya123@gmail.com")
    reg.enter_password("advaiya123")
    reg.click_submit()          

    assert "logout" in driver.page_source.lower()