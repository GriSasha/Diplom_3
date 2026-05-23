from pages.base_page import BasePage
from locators.authorisation_page_locators import AuthorisationPageLocators
from data_stellar import DataStellar

class AuthorisationPage(BasePage):

    def check_login_header(self):
        return self.wait_visibility_of_element(AuthorisationPageLocators.login_header)

    def fill_email_field(self):
        self.add_text_to_element(AuthorisationPageLocators.email_field, DataStellar.email)

    def fill_password_field(self):
        self.add_text_to_element(AuthorisationPageLocators.password_field, DataStellar.password)

    def click_login_button(self):
        self.click_element_if_blocker(AuthorisationPageLocators.blocker, AuthorisationPageLocators.login_button)

    def sign_in(self):
        self.fill_email_field()
        self.fill_password_field()
        self.click_login_button()
    