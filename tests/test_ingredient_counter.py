import allure
from urls import Urls
from pages.main_page import MainPage


class TestIngredientCounter:


    @allure.title('Проверка увеличения счетчика булочки при добавлении в заказ') 
    @allure.description('Добавляем булочку в конструктор, дожидаемся появления в счетчике числа 2.')
    def test_bun_counter_changes_if_bun_used(self, driver):

        page = MainPage(driver)
        page.open_page(Urls.url_stellar)

        page.add_bun_to_constructor()


        assert page.check_bun_counter() == '2'


    @allure.title('Проверка увеличения счетчика соуса при добавлении в заказ') 
    @allure.description('Прокручиваем конструктор до раздела "Соусы", добавляем соус в конструктор, ' \
    'дожидаемся появления в счетчике числа 1.')
    def test_sauce_counter_changes_if_bun_used(self, driver):

        page = MainPage(driver)
        page.open_page(Urls.url_stellar)

        page.scroll_sauce()
        page.add_sauce_to_constructor()
        
        assert page.check_sauce_counter() == '1'


    @allure.title('Проверка увеличения счетчика начинки при добавлении в заказ') 
    @allure.description('Прокручиваем конструктор до раздела "Начинки", добавляем начинку в конструктор, ' \
    'дожидаемся появления в счетчике числа 1.')
    def test_ingredient_counter_changes_if_bun_used(self, driver):

        page = MainPage(driver)
        page.open_page(Urls.url_stellar)

        page.scroll_ingredient()
        page.add_ingredient_to_constructor()
        
        assert page.check_ingredient_counter() == '1'
