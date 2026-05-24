import allure
from urls import Urls
from pages.main_page import MainPage
from pages.ingredient_details_page import IngredientDetailsPage

class TestIngredientsClick:

    @allure.title('Проверка открытия окна "Детали ингредиента" при клике на булочку') 
    @allure.description('Кликаем на булочку, дожидаемся открытия окна "Детали ингредиента".')
    def test_bun_click_opens_details_window(self, driver):

        page = MainPage(driver)
        page_details_window = IngredientDetailsPage(driver)
        page.open_page(Urls.url_stellar)

        page.click_bun()

        assert page_details_window.check_ingredient_details_header()


    @allure.title('Проверка открытия окна "Детали ингредиента" при клике на соус') 
    @allure.description('Прокручиваем конструктор до раздела "Соус", ' \
    'кликаем на соус, дожидаемся открытия окна "Детали ингредиента".')
    def test_sauce_click_opens_details_window(self, driver):

        page = MainPage(driver)
        page_details_window = IngredientDetailsPage(driver)
        page.open_page(Urls.url_stellar)

        page.scroll_sauce()
        page.click_sauce()

        assert page_details_window.check_ingredient_details_header()
    

    @allure.title('Проверка открытия окна "Детали ингредиента" при клике на начинки') 
    @allure.description('Прокручиваем конструктор до раздела "Начинки", ' \
    'кликаем на начинку, дожидаемся открытия окна "Детали ингредиента".')
    def test_ingredient_click_opens_details_window(self, driver):

        page = MainPage(driver)
        page_details_window = IngredientDetailsPage(driver)
        page.open_page(Urls.url_stellar)

        page.scroll_ingredient()
        page.click_ingredient()

        assert page_details_window.check_ingredient_details_header()
    