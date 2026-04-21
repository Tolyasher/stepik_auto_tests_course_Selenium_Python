from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver
import time

import math
# comment added
def calc(x):
  return str(math.log(abs(12*math.sin(int(x)))))

browser = webdriver.Chrome()

browser.get("https://suninjuly.github.io/explicit_wait2.html")

# говорим Selenium проверять в течение 5 секунд, пока кнопка не станет кликабельной
wait = WebDriverWait(browser, 13, poll_frequency=1)
TEXT_FIELD = ("id","price")

wait.until(
        EC.text_to_be_present_in_element(TEXT_FIELD, "$100")
    )

BUTTON_BOOK = ("id","book")

wait.until(
        EC.element_to_be_clickable(BUTTON_BOOK)
    ).click()

selector_value = "#input_value"

x_element = browser.find_element(By.CSS_SELECTOR, selector_value)
x = x_element.text
y = calc(x)

input_answer = browser.find_element(By.CSS_SELECTOR, "#answer")
input_answer.send_keys(y)


# Отправляем заполненную форму
button = browser.find_element("id", "solve")
button.click()

# Проверяем, что смогли зарегистрироваться
# ждем загрузки страницы
time.sleep(5)






