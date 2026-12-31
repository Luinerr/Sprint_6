from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class BasePage:

    _TIMEOUT = 10

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(driver, self._TIMEOUT)

    def scroll_to_element(self, locator):
        questions = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'start'});", questions)

    def click(self, locator):
        self.wait.until(EC.visibility_of_element_located(locator)).click()

    def get_element(self, locator):
        return self.wait.until(EC.visibility_of_any_elements_located(locator))

    def get_element_by_find(self, locator):
        return self.driver.find_element(*locator)

    def get_element_text(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator)).text

    def enter_text(self, locator, data):
        self.wait.until(EC.visibility_of_element_located(locator)).send_keys(data)

    def switch_to_window(self, tab):
        self.driver.switch_to.window(tab)

    def url_to_be(self, url):
        return self.wait.until(EC.url_to_be(url))
    
    def get_window_handles(self):
        return self.driver.window_handles

    def go_back(self):
        self.driver.back()
