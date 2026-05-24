from selenium.webdriver.common.by import By

class IngredientsDetailsPageLocators:

    details_window = (By.XPATH, "//div[contains(@class,'Modal_modal__contentBox__sCy8X pt-10 pb-15') "
                        "and .//h2[normalize-space()='Детали ингредиента']]")
    close_button = (By.XPATH, "//button[contains(@class, 'Modal_modal__close_modified__3V5XS Modal_modal__close__TnseK') "
                    "and @type='button']")
    
    blocker = (By.CSS_SELECTOR, ".Modal_modal_overlay__x2ZCr")