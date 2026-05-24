from selenium.webdriver.common.by import By

class AuthorisationPageLocators:
    login_header = (By.XPATH, ".//main/div/h2[text()='Вход']")
    email_field = (By.XPATH, "//div[label[text()='Email']]//input[@type='text']")
    password_field = (By.XPATH, "//div[label[text()='Пароль']]//input[@type='password']")
    login_button = (By.XPATH, ".//button[text()='Войти']")
    blocker = (By.CSS_SELECTOR, ".Modal_modal_overlay__x2ZCr")