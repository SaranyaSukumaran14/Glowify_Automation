from pages.base_page import BasePage


class PaymentPage(BasePage):

    def verify_payment_page(self):
        assert "payment" in self.driver.page_source.lower()
        print("Payment page loaded successfully")