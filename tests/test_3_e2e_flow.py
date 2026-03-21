from pages.login_page import LoginPage
from pages.home_page import HomePage
from pages.shop_page import ShopPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.payment_page import PaymentPage
from config.config import Config

def test_complete_e2e(driver):

    login = LoginPage(driver)
    home = HomePage(driver)
    shop = ShopPage(driver)
    cart = CartPage(driver)
    checkout = CheckoutPage(driver)
    payment = PaymentPage(driver)
    

    login.login(Config.USER_EMAIL, Config.USER_PASSWORD)

    home.open_about()

    home.open_haircare()

    shop.open_loreal_product()
    shop.add_product()

    cart.open_cart()
    cart.proceed_checkout()

    checkout.fill_shipping(Config)
    checkout.select_shipping()
    checkout.place_order_click()
    
    payment.verify_payment_page()

