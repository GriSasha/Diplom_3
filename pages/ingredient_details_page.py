from locators.ingredients_details_page_locators import IngredientsDetailsPageLocators
from pages.base_page import BasePage


class IngredientDetailsPage(BasePage):
    def check_ingredient_details_header(self):
        return self.wait_visibility_of_element(IngredientsDetailsPageLocators.details_window)

    def click_close_button(self):
        self.wait_element_to_be_clickable(IngredientsDetailsPageLocators.close_button)
        self.click_with_js(IngredientsDetailsPageLocators.close_button)
        
    def details_window_is_closed(self):
        return self.wait_overlay_disappears(IngredientsDetailsPageLocators.details_window)

    