from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage

class MainPage(BasePage):

    def check_constructor_header(self):
        return self.wait_visibility_of_element(MainPageLocators.constructor_header)
    
    def check_main_page_header(self):
        return self.wait_visibility_of_element(MainPageLocators.main_page_header)
    
    def check_bun_header(self):
        return self.wait_visibility_of_element(MainPageLocators.bun_header)
    
    def click_order_button(self):
        self.click_element_if_blocker(MainPageLocators.blocker, MainPageLocators.order_button)

    def click_order_list_link(self):
        self.click_element_if_blocker(MainPageLocators.blocker, MainPageLocators.order_list_link)

    def click_constructor_link(self):
        self.click_element_if_blocker(MainPageLocators.blocker, MainPageLocators.constructor_link)

    def click_bun(self):
        self.click_element_if_blocker(MainPageLocators.blocker, MainPageLocators.bun)

    def click_sauce(self):
        self.click_element_if_blocker(MainPageLocators.blocker, MainPageLocators.sauce)

    def click_ingredient(self):
        self.click_element_if_blocker(MainPageLocators.blocker, MainPageLocators.ingredient)

    def add_bun_to_constructor(self):
        self.wait_overlay_disappears(MainPageLocators.blocker)
        self.drag_and_drop(MainPageLocators.bun, MainPageLocators.burger_constructor)

    def add_sauce_to_constructor(self):
        self.wait_overlay_disappears(MainPageLocators.blocker)
        self.drag_and_drop(MainPageLocators.sauce, MainPageLocators.burger_constructor)
    
    def add_ingredient_to_constructor(self):
        self.wait_overlay_disappears(MainPageLocators.blocker)
        self.drag_and_drop(MainPageLocators.ingredient, MainPageLocators.burger_constructor)

    def check_ingredient_counter(self):
        return self.get_text_from_element(MainPageLocators.ingredient_counter)

    def check_sauce_counter(self):
        return self.get_text_from_element(MainPageLocators.sauce_counter)

    def check_bun_counter(self):
        return self.get_text_from_element(MainPageLocators.bun_counter)

    def click_authorisation_button(self):
        self.click_element_if_blocker(MainPageLocators.blocker, MainPageLocators.login_account_button)

    def check_order_button_text(self):
        return self.get_text_from_element(MainPageLocators.order_button)

    def scroll_sauce(self):
        self.scroll_to_element(MainPageLocators.sauce_header)

    def scroll_ingredient(self):
        self.scroll_to_element(MainPageLocators.ingredient_header)
    
    def construct_burger(self):
        self.check_bun_header()
        self.add_bun_to_constructor()
        self.scroll_sauce()
        self.add_sauce_to_constructor()
        self.scroll_ingredient()
        self.add_ingredient_to_constructor()

    



    






    
