import allure
from urls import Urls
from pages.main_page import MainPage
from pages.order_list_page import OrderListPage

class TestOrderLinkButtonClick:

    @allure.title('Проверка перехода по клику на кнопку "Лента Заказов"') 
    @allure.description('Дожидаемся загрузки заголовка главной страницы, кликаем на кнопку "Лента заказов", ' \
    'проверяем заголовок раздела "Лента заказов".')
    def test_order_list_button_click(self, driver):

        page = MainPage(driver)
        order_page = OrderListPage(driver)
        page.open_page(Urls.url_stellar)

        page.check_main_page_header()
        page.click_order_list_link()

        assert order_page.check_order_list_page_header()

