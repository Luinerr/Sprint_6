from selenium.webdriver.common.by import By

QUESTIONS_LOCATOR = (By.XPATH, "//div[@class='accordion']")

QUESTION_PRICE_BUTTON_LOCATOR = (By.XPATH, "//div[@class='accordion__button' and text()='Сколько это стоит? И как оплатить?']")
QUESTION_SEVERAL_ORDERS_BUTTON_LOCATOR = (By.XPATH, "//div[@class='accordion__button' and text()='Хочу сразу несколько самокатов! Так можно?']")
QUESTION_TIME_BUTTON_LOCATOR = (By.XPATH, "//div[@class='accordion__button' and text()='Как рассчитывается время аренды?']")
QUESTION_TODAY_BUTTON_LOCATOR = (By.XPATH, "//div[@class='accordion__button' and text()='Можно ли заказать самокат прямо на сегодня?']")
QUESTION_PROLONGATION_BUTTON_LOCATOR = (By.XPATH, "//div[@class='accordion__button' and text()='Можно ли продлить заказ или вернуть самокат раньше?']")
QUESTION_CHARGING_BUTTON_LOCATOR = (By.XPATH, "//div[@class='accordion__button' and text()='Вы привозите зарядку вместе с самокатом?']")
QUESTION_CANCELATION_BUTTON_LOCATOR = (By.XPATH, "//div[@class='accordion__button' and text()='Можно ли отменить заказ?']")
QUESTION_MKAD_BUTTON_LOCATOR = (By.XPATH, "//div[@class='accordion__button' and text()='Я жизу за МКАДом, привезёте?']")

ANSWER_PRICE_LOCATOR = (By.XPATH, f"{QUESTION_PRICE_BUTTON_LOCATOR[1]}/../following-sibling::div[@class='accordion__panel']/p")
ANSWER_SEVERAL_ORDERS_LOCATOR = (By.XPATH, f"{QUESTION_SEVERAL_ORDERS_BUTTON_LOCATOR[1]}/../following-sibling::div[@class='accordion__panel']/p")
ANSWER_TIME_LOCATOR = (By.XPATH, f"{QUESTION_TIME_BUTTON_LOCATOR[1]}/../following-sibling::div[@class='accordion__panel']/p")
ANSWER_TODAY_LOCATOR = (By.XPATH, f"{QUESTION_TODAY_BUTTON_LOCATOR[1]}/../following-sibling::div[@class='accordion__panel']/p")
ANSWER_PROLONGATION_LOCATOR = (By.XPATH, f"{QUESTION_PROLONGATION_BUTTON_LOCATOR[1]}/../following-sibling::div[@class='accordion__panel']/p")
ANSWER_CHARGING_LOCATOR = (By.XPATH, f"{QUESTION_CHARGING_BUTTON_LOCATOR[1]}/../following-sibling::div[@class='accordion__panel']/p")
ANSWER_CANCELATION_LOCATOR = (By.XPATH, f"{QUESTION_CANCELATION_BUTTON_LOCATOR[1]}/../following-sibling::div[@class='accordion__panel']/p")
ANSWER_MKAD_LOCATOR = (By.XPATH, f"{QUESTION_MKAD_BUTTON_LOCATOR[1]}/../following-sibling::div[@class='accordion__panel']/p")

BUTTON_CREATE_ORDER_LOCATOR_UPSTAIRS = (By.XPATH, "//div[contains(@class, 'Header_Nav')]/button[contains(@class, 'Button_Button') and text()='Заказать']")
BUTTON_CREATE_ORDER_LOCATOR_DOWNSTAIRS = (By.XPATH, "//button[contains(@class, 'Button_Middle') and text()='Заказать']")