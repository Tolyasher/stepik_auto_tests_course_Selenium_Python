from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math

def calc(x):
  return str(math.log(abs(12*math.sin(int(x)))))

try:
    link = "https://suninjuly.github.io/get_attribute.html"
    browser = webdriver.Chrome()
    browser.get(link)



    treasure_img = browser.find_element(By.CSS_SELECTOR, "#treasure")
    treasure_img_valuex = treasure_img.get_attribute("valuex")
    print(treasure_img_valuex)
    time.sleep(1)

    y = calc(treasure_img_valuex)

    input_answer = browser.find_element(By.CSS_SELECTOR, "#answer")
    input_answer.send_keys(y)
    time.sleep(1)

    robot_check_box = browser.find_element(By.CSS_SELECTOR, "#robotCheckbox")
    robot_check_box.click()
    time.sleep(1)

    robot_radio = browser.find_element(By.CSS_SELECTOR, "#robotsRule")
    robot_radio.click()
    time.sleep(2)

    # Отправляем заполненную форму
    button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    button.click()


    # Проверяем, что смогли зарегистрироваться
    # ждем загрузки страницы
    time.sleep(5)


finally:
    # ожидание чтобы визуально оценить результаты прохождения скрипта
    time.sleep(10)
    # закрываем браузер после всех манипуляций
    browser.quit()