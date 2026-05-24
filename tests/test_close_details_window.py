import allure
from urls import Urls
from pages.main_page import MainPage
from pages.ingredient_details_page import IngredientDetailsPage

class TestCloseDetailsWindow:
    @allure.title('Проверка закрытия окна "Детали ингредиента"') 
    @allure.description('Кликаем на булочку, дожидаемся открытия окна "Детали ингредиента", ' \
    'кликаем на кнопку закрытия. Дожидаемся, что окно действительно закрылось.')
    def test_close_details_window(self, driver):

        page = MainPage(driver)
        page_details_window = IngredientDetailsPage(driver)
        page.open_page(Urls.url_stellar)

        page.click_bun()

        page_details_window.check_ingredient_details_header()

        page_details_window.click_close_button()

        assert page_details_window.details_window_is_closed()

    