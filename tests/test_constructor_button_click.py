import allure
from urls import Urls
from pages.main_page import MainPage

class TestConstructorButtonClick:
    @allure.title('Проверка перехода по клику на кнопку "Конструктор"') 
    @allure.description('Дожидаемся загрузки заголовка главной страницы, кликаем на кнопку "Конструктор", ' \
    'проверяем заголовок раздела "Конструктор".')
    def test_constructor_button_click(self, driver):

        page = MainPage(driver)
        page.open_page(Urls.url_stellar)

        page.check_main_page_header()
        page.click_constructor_link()

        assert page.check_constructor_header()

