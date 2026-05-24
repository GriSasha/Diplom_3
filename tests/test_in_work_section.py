import allure
from urls import Urls
from pages.main_page import MainPage
from pages.authorisation_page import AuthorisationPage
from pages.order_list_page import OrderListPage
from pages.confirm_window_page import ConfirmWindowPage

class TestOrderNumberInWork:

    @allure.title('Проверка появления номера оформленного заказа в разделе "В работе"') 
    @allure.description('Заходим в уже созданный аккаунт, создаем бургер, нажимаем на кнопку "Оформить заказ". ' \
    'Сохраняем номер заказа в переменную "order_number", переходим в раздел "Лента заказов". ' \
    'Проверяем, что созданный заказ действительно находится в разделе "В работе". ')
    def test_order_number_is_in_section_work(self, driver):

        main_page = MainPage(driver)
        order_list_page = OrderListPage(driver)
        auth_page = AuthorisationPage(driver)
        confirm_window = ConfirmWindowPage(driver)
        main_page.open_page(Urls.url_stellar)

        main_page.click_authorisation_button()
        auth_page.check_login_header()
        auth_page.sign_in()

        main_page.check_constructor_header()

        main_page.construct_burger()
        main_page.click_order_button()

        confirm_window.check_confirm_window_header()
        order_number = confirm_window.get_order_number()
        confirm_window.click_close_button()

        main_page.click_order_list_link()
        order_list_page.check_order_list_page_header()
        order_list_page.wait_order_in_work(order_number)
        

        assert order_number in order_list_page.get_in_work_order()






        
