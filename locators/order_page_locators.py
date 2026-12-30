from selenium.webdriver.common.by import By

INPUT_NAME_LOCATOR = (By.XPATH, "//input[@placeholder='* Имя']")
INPUT_SECOND_NAME_LOCATOR = (By.XPATH, "//input[@placeholder='* Фамилия']")
INPUT_ADDRESS_LOCATOR = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
INPUT_PHONE_NUMBER_LOCATOR = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
BUTTON_NEXT_LOCATOR = (By.XPATH, "//button[text()='Далее']")
BUTTON_CREATE_ORDER_SECOND_PAGE_LOCATOR = (By.XPATH, "//div[contains(@class, 'Order_Buttons')]/button[contains(@class, 'Button_Middle') and text()='Заказать']")
BUTTON_YES_ORDER_LOCATOR = (By.XPATH, "//button[text()='Да']")
BUTTON_SHOW_ORDER_LOCATOR = (By.XPATH, "//button[text()='Посмотреть статус']")
COOKIE_BUTTON_LOCATOR = (By.ID, 'rcc-confirm-button')
INPUT_UNDERGROUND_LOCATOR = (By.CLASS_NAME, 'select-search')
DROP_DOWN_LIST_LOCATOR = (By.XPATH, "//ul[@class='select-search__options']")
STATION_LOCATOR = (By.XPATH, f"{DROP_DOWN_LIST_LOCATOR[1]}/li[@class='select-search__row']")
CALENDAR_LOCATOR = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
OPENED_CALENDAR_LOCATOR = (By.XPATH, "//div[@class='react-datepicker__month']")
CALENDAR_DAY_LOCATOR = (By.XPATH,
    f"{OPENED_CALENDAR_LOCATOR[1]}/div[@class='react-datepicker__week']"
    "/div[@role='button' and @aria-disabled='false']",
)
DROP_DOWN_DURATION_LOCATOR = (By.XPATH, "//div[contains(@class, 'Dropdown-placeholder')]")
DROP_DOWN_DURATION_LIST_LOCATOR = (By.XPATH, "//div[@class='Dropdown-menu']/div[@role='option']")
COLOR_BLACK_LOCATOR = (By.XPATH, "//label[@for='black']")
COLOR_GREY_LOCATOR = (By.XPATH, "//label[@for='grey']")
MODAL_ORDER_CREATED_LOCATOR = (By.XPATH, "//div[contains(@class, 'Order_Modal')]")
MODAL_TEXT_ORDER_CREATED_LOCATOR = (By.XPATH, "//div[text()='Заказ оформлен']")
ORDER_NUMBER_LOCATOR = ORDER_NUMBER_LOCATOR = (By.XPATH, "//div[contains(text(), 'Номер заказа:')]")
LOGO_YANDEX_LOCATOR = (By.XPATH, "//img[@alt='Yandex']")
LOGO_SCOOTER_LOCATOR = (By.XPATH, "//img[@alt='Scooter']")