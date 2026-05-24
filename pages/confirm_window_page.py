from pages.base_page import BasePage
from locators.confirm_window_page_locators import ConfirmWindowPageLocators

class ConfirmWindowPage(BasePage):

    def check_confirm_window_header(self):
        return self.wait_visibility_of_element(ConfirmWindowPageLocators.confirm_window_header)
    
    def get_order_number(self):
        self.wait_visibility_of_element(ConfirmWindowPageLocators.order_number)
        self.wait_for_valid_text_in_element(ConfirmWindowPageLocators.order_number, '9999')
        return self.get_text_from_element(ConfirmWindowPageLocators.order_number)

    def click_close_button(self):
        self.wait_element_to_be_clickable(ConfirmWindowPageLocators.close_button)
        self.click_with_js(ConfirmWindowPageLocators.close_button)
        self.wait_overlay_disappears(ConfirmWindowPageLocators.blocker)


    