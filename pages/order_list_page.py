from locators.order_list_page_locators import OrderListPageLocators
from pages.base_page import BasePage

class OrderListPage(BasePage):

    def check_order_list_page_header(self):
        return self.wait_visibility_of_element(OrderListPageLocators.order_list_page_header)
    
    def check_all_time_order_header(self):
        return self.wait_visibility_of_element(OrderListPageLocators.all_time_orders_header)
    
    def check_today_order_header(self):
        return self.wait_visibility_of_element(OrderListPageLocators.today_orders_header)
    
    def get_all_time_order(self):
        self.check_order_list_page_header()
        return int(self.wait_visibility_of_element(OrderListPageLocators.all_time_orders_counter).text)
    
    def get_today_order(self):
        self.check_order_list_page_header()
        return int(self.wait_visibility_of_element(OrderListPageLocators.today_orders_counter).text)

    def get_in_work_order(self):
        return self.get_text_from_element(OrderListPageLocators.in_work)
    
    def click_constructor_link(self):
        self.click_element_if_blocker(OrderListPageLocators.blocker, OrderListPageLocators.constructor_link)

    def wait_all_time_order_increase(self, before_orders, time=20):
        return self.wait_number_in_element_to_be_greater_than(
            OrderListPageLocators.all_time_orders_counter,before_orders,time)
    
    def wait_today_order_increase(self, before_orders, time=20):
        return self.wait_number_in_element_to_be_greater_than(
            OrderListPageLocators.today_orders_counter,before_orders,time)
    
    def wait_order_in_work(self, order_number):
        return self.wait_for_text_in_element(OrderListPageLocators.in_work, order_number)
    

