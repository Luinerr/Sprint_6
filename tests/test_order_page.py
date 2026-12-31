import allure
import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from pages.main_page import MainPage
from pages.order_page import OrderPage
from src.data.data_order_page import DATA_ORDER


class TestOrderPage:

    driver: WebDriver

    
    @allure.title('Проверка созданий заказов')
    @pytest.mark.parametrize('color, duration, button', DATA_ORDER)
    def test_create_order_upstairs(self, driver, color, duration, button):

        main_page = MainPage(driver)
        main_page.click_button_order(button)

        order_page = OrderPage(driver)
        order_page.create_order(color, duration)
        
        order_page.check_modal_created_order_is_visible()
        order_page.open_order()
        order_page.check_scooter_logo()
        order_page.return_to_prev_page()
        order_page.check_yandex_logo()
