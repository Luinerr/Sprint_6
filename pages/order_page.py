import random

import allure
from faker import Faker
from selenium.webdriver.remote.webdriver import WebDriver

from locators.order_page_locators import COOKIE_BUTTON_LOCATOR, INPUT_UNDERGROUND_LOCATOR, \
    STATION_LOCATOR, DROP_DOWN_DURATION_LOCATOR, DROP_DOWN_DURATION_LIST_LOCATOR, \
    CALENDAR_LOCATOR, CALENDAR_DAY_LOCATOR, COLOR_BLACK_LOCATOR, COLOR_GREY_LOCATOR, \
    ORDER_NUMBER_LOCATOR, INPUT_NAME_LOCATOR, INPUT_SECOND_NAME_LOCATOR, INPUT_ADDRESS_LOCATOR, \
    INPUT_PHONE_NUMBER_LOCATOR, BUTTON_NEXT_LOCATOR, BUTTON_CREATE_ORDER_SECOND_PAGE_LOCATOR, \
    BUTTON_YES_ORDER_LOCATOR, BUTTON_SHOW_ORDER_LOCATOR, MODAL_ORDER_CREATED_LOCATOR, \
    MODAL_TEXT_ORDER_CREATED_LOCATOR, LOGO_SCOOTER_LOCATOR, LOGO_YANDEX_LOCATOR
from pages.base_page import BasePage
from src.constants import BASE_URL, YA_URL


class OrderPage(BasePage):

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    @allure.step('Выбираем метро')
    def choose_underground(self):
        cookie_button = self.get_element_by_find(COOKIE_BUTTON_LOCATOR)
        if cookie_button.is_displayed():
            cookie_button.click()

        self.click(INPUT_UNDERGROUND_LOCATOR)
        stations = self.get_element(STATION_LOCATOR)
        station = random.choice(stations)
        station.click()

    @allure.step('Выбираем длительность аренды')
    def choose_duration(self, duration):
        self.click(DROP_DOWN_DURATION_LOCATOR)
        durations = self.get_element(DROP_DOWN_DURATION_LIST_LOCATOR)
        durations[duration - 1].click()

    @allure.step('Выбираем дату для подгона')
    def choose_date(self):
        self.click(CALENDAR_LOCATOR)
        days = self.get_element(CALENDAR_DAY_LOCATOR)
        random.choice(days).click()

    @allure.step('Выбираем цвет')
    def choose_color(self, color):
        if color == 'black':
            self.click(COLOR_BLACK_LOCATOR)
        elif color == 'grey':
            self.click(COLOR_GREY_LOCATOR)

    @allure.step('Получаем номер заказа')
    def get_order_number(self):
        text = self.get_element_text(ORDER_NUMBER_LOCATOR)
        return text.split('Номер заказа:', 1)[1].split('.', 1)[0].strip()

    @allure.step('Создаем заказ')
    def create_order(self, color, duration):
        faker = Faker('ru_Ru')
        
        self.enter_text(INPUT_NAME_LOCATOR, faker.first_name())
        self.enter_text(INPUT_SECOND_NAME_LOCATOR, faker.last_name())
        self.enter_text(INPUT_ADDRESS_LOCATOR, faker.address().replace("(", "").replace(")", "").replace("/", "")[:49])
        self.enter_text(INPUT_PHONE_NUMBER_LOCATOR, faker.msisdn())
        self.choose_underground()
        self.click(BUTTON_NEXT_LOCATOR)
        
        self.choose_date()
        self.choose_duration(duration)
        self.choose_color(color)
        self.click(BUTTON_CREATE_ORDER_SECOND_PAGE_LOCATOR)
        self.click(BUTTON_YES_ORDER_LOCATOR)

    @allure.step('Переходим на страницу заказа из модального окна')
    def open_order(self):
        self.click(BUTTON_SHOW_ORDER_LOCATOR)

    @allure.step('Проверяем, что появилось модальное окно с оформленным заказом')
    def check_modal_created_order_is_visible(self):
        assert self.get_element(MODAL_ORDER_CREATED_LOCATOR)
        assert self.get_element(MODAL_TEXT_ORDER_CREATED_LOCATOR)
        assert self.get_order_number().isdigit()

    @allure.step('Проверяем переход на главную страницу Самоката')
    def check_scooter_logo(self):
        self.click(LOGO_SCOOTER_LOCATOR)
        assert self.url_to_be(BASE_URL)

    @allure.step('Проверяем переход на главную страницу Яндекса')
    def check_yandex_logo(self):
        self.click(LOGO_YANDEX_LOCATOR)
        
        tabs = self.get_window_handles()
        self.switch_to_window(tabs[1])
        assert self.url_to_be(YA_URL)
        self.switch_to_window(tabs[0])

    @allure.step('Возвращаемся на предыдущую страницу')
    def return_to_prev_page(self):
        self.go_back()
