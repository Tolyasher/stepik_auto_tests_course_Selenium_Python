import time
import math

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.chrome.service import Service


@pytest.fixture(scope="function")
def browser():
    print("\nstart browser for test..")
    options = webdriver.ChromeOptions()
    # Отключаем менеджер паролей и всплывающие окна
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False
    })
    browser = webdriver.Chrome(options=options)
    yield browser
    print("\nquit browser..")
    browser.quit()

@pytest.mark.parametrize('number', ["236895", "236896", "236897", "236898", "236899", "236903", "236904", "236905"])
def test_guest_should_see_login_link(browser, number):
    link = f"https://stepik.org/lesson/{number}/step/1"
    LOGIN_BUTTON = ("xpath", "//a[@id='ember503']")
    LOGIN_EMAIL = ("xpath", "//input[@name='login']")
    LOGIN_PASS = ("xpath", "//input[@name='password']")
    LOGIN_BTN = ("xpath", "//button[text() = 'Войти']")
    TEXT_AREA = ("xpath", "//textarea[@placeholder = 'Напишите ваш ответ здесь...']")
    SEND_BTN = ("xpath", "//button[text() = 'Отправить']")
    RESULT_FIELD = ("xpath", "//p[@class='smart-hints__hint']")

    wait = WebDriverWait(browser, 13, poll_frequency=1)

    browser.get(link)
    time.sleep(3)
    #browser.find_element(*LOGIN_BUTTON).click()
    #browser.find_element(*LOGIN_EMAIL).send_keys("tolyasher2000@mail.ru")
    # browser.find_element(*LOGIN_PASS).send_keys("Predator170")
    # browser.find_element(*LOGIN_BTN).click()
    wait.until(EC.element_to_be_clickable(LOGIN_BUTTON)).click()
    wait.until(EC.element_to_be_clickable(LOGIN_EMAIL)).send_keys("tolyasher2000@mail.ru")
    wait.until(EC.element_to_be_clickable(LOGIN_PASS)).send_keys("Predator170")
    wait.until(EC.element_to_be_clickable(LOGIN_BTN)).click()
    time.sleep(6)

    answer = math.log(int(time.time()))
    # browser.find_element(*TEXT_AREA).send_keys(answer)
    # time.sleep(2)
    # browser.find_element(*SEND_BTN).click()
    # time.sleep(8)
    # result_string = browser.find_element(*RESULT_FIELD).text
    # time.sleep(7)
    wait.until(EC.element_to_be_clickable(TEXT_AREA)).send_keys(answer)
    wait.until(EC.element_to_be_clickable(SEND_BTN)).click()
    result_string = wait.until(EC.visibility_of_element_located(RESULT_FIELD)).text
    time.sleep(3)
    assert result_string == "Correct!", "Should be Correct!"