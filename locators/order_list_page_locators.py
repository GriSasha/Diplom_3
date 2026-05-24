from selenium.webdriver.common.by import By

class OrderListPageLocators:
     
    order_list_page_header = (By.XPATH, "//h1[normalize-space()='Лента заказов']")

    all_time_orders_header = (By.XPATH, "//div[contains(@class, 'undefined mb-15') "
                            "and normalize-space()='Выполнено за все время:']")
    all_time_orders_counter = (By.XPATH, "//p[normalize-space()='Выполнено за все время:']/following-sibling::p")

    today_orders_header = (By.XPATH, "//div[contains(@class, 'OrderFeed_ordersData__1L6Iv') "
                            "and normalize-space()='Выполнено за сегодня:']")
    today_orders_counter = (By.XPATH, "//p[normalize-space()='Выполнено за сегодня:']/following-sibling::p")

    in_work = (By.XPATH, "(//ul[contains(@class, 'OrderFeed_orderList')])[2]")


    blocker = (By.CSS_SELECTOR, ".Modal_modal_overlay__x2ZCr")
    constructor_link = (By.XPATH, "//header//a[normalize-space()='Конструктор']")
