from selenium.webdriver.common.by import By

class MainPageLocators:

    constructor_header = (By.XPATH, "//h1[contains(@class,'text text_type_main-large mb-5 mt-10') "
                        "and normalize-space()='Соберите бургер']")
    
    login_account_button = (By.XPATH, ".//button[text()='Войти в аккаунт']")
    order_button = (By.XPATH, ".//button[text()='Оформить заказ']")

    main_page_header = (By.XPATH, "//*[@id='root']/div/header/nav/div")

    constructor_link = (By.XPATH, "//header//a[normalize-space()='Конструктор']")
    burger_constructor = (By.XPATH, "//div[contains(@class, 'constructor-element_pos_top')]")
    order_list_link = (By.XPATH, "//header//a[normalize-space()='Лента Заказов']")

    bun = (By.XPATH, "//a[contains(@href, '/ingredient/61c0c5a71d1f82001bdaaa6d') "
            "and .//p[normalize-space()='Флюоресцентная булка R2-D3']]")

    bun_counter = (By.XPATH, "//*[@href='/ingredient/61c0c5a71d1f82001bdaaa6d']//p[@class='counter_counter__num__3nue1']")

    sauce = (By.XPATH, "//a[contains(@href, '/ingredient/61c0c5a71d1f82001bdaaa72') "
                "and .//p[normalize-space()='Соус Spicy-X']]")
    sauce_counter = (By.XPATH, "//*[@href='/ingredient/61c0c5a71d1f82001bdaaa72']//p[@class='counter_counter__num__3nue1']")

    ingredient = (By.XPATH, "//a[contains(@href, '/ingredient/61c0c5a71d1f82001bdaaa6f') "
                        "and .//p[normalize-space()='Мясо бессмертных моллюсков Protostomia']]")
    ingredient_counter = (By.XPATH, "//*[@href='/ingredient/61c0c5a71d1f82001bdaaa6f']//p[@class='counter_counter__num__3nue1']")

    menu = (By.XPATH, "//div[@class = 'BurgerIngredients_ingredients__menuContainer__Xu3Mo']")

    bun_header = (By.XPATH, "//section//h2[normalize-space()='Булки']")
    sauce_header = (By.XPATH, "//section//h2[normalize-space()='Соусы']")
    ingredient_header = (By.XPATH, "//span[text()='Начинки']")

    blocker = (By.CSS_SELECTOR, ".Modal_modal_overlay__x2ZCr")