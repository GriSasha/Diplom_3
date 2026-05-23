import allure
from urls import Urls
from pages.main_page import MainPage
from pages.authorisation_page import AuthorisationPage
from pages.order_list_page import OrderListPage
from pages.confirm_window_page import ConfirmWindowPage

class TestAllTimesOrderCounter:

    def test_all_time_order_counter_increase(self, driver):

        main_page = MainPage(driver)
        order_list_page = OrderListPage(driver)
        auth_page = AuthorisationPage(driver)
        confirm_window = ConfirmWindowPage(driver)
        main_page.open_page(Urls.url_stellar)

        main_page.click_authorisation_button()
        auth_page.check_login_header()
        auth_page.sign_in()

        main_page.check_constructor_header()

        main_page.click_order_list_link()
        order_list_page.check_order_list_page_header()
        before_orders = order_list_page.get_all_time_order()

        order_list_page.click_constructor_link()
        main_page.check_constructor_header()

        main_page.construct_burger()
        main_page.click_order_button()

        confirm_window.check_confirm_window_header()
        confirm_window.click_close_button()

        main_page.click_order_list_link()
        order_list_page.check_order_list_page_header()
        order_list_page.wait_all_time_order_increase(before_orders)

        assert before_orders < order_list_page.get_all_time_order()





        
