import allure

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators.main_page_locators import BUTTON_CREATE_ORDER_UP
from pages.base_page import BasePage

class MainPage(BasePage):

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    @allure.step('Скролим до вопроса')
    def scroll_to_question(self, question_locator):
        self.scroll_to_element(question_locator)

    @allure.step('Кликаем на вопрос')
    def click_to_question(self, question_locator):
        self.click(question_locator)

    @allure.step('Открыть форму заказа')
    def click_button_order(self):
        self.click(BUTTON_CREATE_ORDER_UP)

    @allure.step('Получаем текст вопроса')
    def get_question_text(self, question_locator):
        return self.get_element_text(question_locator)
