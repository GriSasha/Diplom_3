from selenium.webdriver.common.by import By

class ConfirmWindowPageLocators:

    confirm_window_header = (By.XPATH, "//div[contains(@class, 'Modal_modal__contentBox')]//p[normalize-space()='идентификатор заказа']")
    order_number = (By.XPATH, "//div[contains(@class, 'Modal_modal__contentBox')]//h2[contains(@class, 'text_type_digits-large')]")
    
    close_button = (By.XPATH, "//div[contains(@class, 'Modal_modal__container')]//button[@type='button']")

    blocker = (By.CSS_SELECTOR, ".Modal_modal_overlay__x2ZCr")
