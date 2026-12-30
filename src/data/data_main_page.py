from locators.main_page_locators import *


DATA_QUESTION_ANSWER_LOCATORS = [
    ('о стоимости', QUESTION_PRICE_BUTTON_LOCATOR, ANSWER_PRICE_LOCATOR, 'Сутки — 400 рублей. Оплата курьеру — наличными или картой.'),
    ('о нескольких самокатах' ,QUESTION_SEVERAL_ORDERS_BUTTON_LOCATOR, ANSWER_SEVERAL_ORDERS_LOCATOR, 'Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим.'),
    ('о расчете аренды', QUESTION_TIME_BUTTON_LOCATOR, ANSWER_TIME_LOCATOR, 'Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30.'),
    ('о продлении', QUESTION_TODAY_BUTTON_LOCATOR, ANSWER_TODAY_LOCATOR, 'Только начиная с завтрашнего дня. Но скоро станем расторопнее.'),
    ('о расчете аренды', QUESTION_PROLONGATION_BUTTON_LOCATOR, ANSWER_PROLONGATION_LOCATOR, 'Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010.'),
    ('о зарядке', QUESTION_CHARGING_BUTTON_LOCATOR, ANSWER_CHARGING_LOCATOR, 'Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится.'),
    ('об отмене', QUESTION_CANCELATION_BUTTON_LOCATOR, ANSWER_CANCELATION_LOCATOR, 'Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои.'),
    ('о МКАДЕ', QUESTION_MKAD_BUTTON_LOCATOR, ANSWER_MKAD_LOCATOR, 'Да, обязательно. Всем самокатов! И Москве, и Московской области.')
]