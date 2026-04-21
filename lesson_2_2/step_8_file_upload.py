from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os


try:
    link = "https://suninjuly.github.io/file_input.html"
    browser = webdriver.Chrome()
    browser.get(link)



    first_name_filed = browser.find_element("xpath", "//input[@name='firstname']")
    first_name_filed.send_keys("Ivan")


    first_name_filed = browser.find_element("xpath", "//input[@name='lastname']")
    first_name_filed.send_keys("Sherstobitov")

    first_name_filed = browser.find_element("xpath", "//input[@name='email']")
    first_name_filed.send_keys("tolya@mail.ru")
    time.sleep(1)

    upload_field = browser.find_element("xpath", "//input[@type='file']")
    upload_field.send_keys(f"{os.getcwd()}/downloads/test_file.txt")
    time.sleep(1)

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