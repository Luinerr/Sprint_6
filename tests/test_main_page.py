import allure
import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from pages.main_page import MainPage
from src.data.data_main_page import DATA_QUESTION_ANSWER_LOCATORS


class TestMainPage:

    driver: WebDriver

    @allure.title('Проверка ответа на вопрос {question}')
    @pytest.mark.parametrize('question, question_locator, answer_locator, text', DATA_QUESTION_ANSWER_LOCATORS)
    def test_open_question(self, driver, question, question_locator, answer_locator, text):

        main_page = MainPage(driver)
        main_page.scroll_to_question(question_locator)
        main_page.click_to_question(question_locator)

        with allure.step('Проверяем, что отображается корректный текст'):
            assert main_page.get_element_text(answer_locator) == text