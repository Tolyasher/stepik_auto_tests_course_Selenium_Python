from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver
import time
import unittest


class TestReg(unittest.TestCase):
    def test_reg1(self):
        link1 = "http://suninjuly.github.io/registration1.html"
        browser = webdriver.Chrome()
        browser.get(link1)
        first_namme = browser.find_element(By.XPATH, "//input[@placeholder='Input your first name']")
        first_namme.send_keys("Ivan")
        last_name = browser.find_element(By.XPATH, "//input[@placeholder='Input your last name']")
        last_name.send_keys("Petrov")
        email = browser.find_element(By.XPATH, "//input[@placeholder='Input your email']")
        email.send_keys("Smolensk@mail.ru")
        phone = browser.find_element(By.XPATH, "//input[@placeholder='Input your phone:']")
        phone.send_keys("1234567")
        address = browser.find_element(By.XPATH, "//input[@placeholder='Input your address:']")
        address.send_keys("Kudrovo Evropeyskiy prospect 5")
        time.sleep(5)

        # Отправляем заполненную форму
        button = browser.find_element(By.CSS_SELECTOR, "button.btn")
        button.click()

        # Проверяем, что смогли зарегистрироваться
        # ждем загрузки страницы
        time.sleep(1)

        # находим элемент, содержащий текст
        welcome_text_elt = browser.find_element(By.TAG_NAME, "h1")
        # записываем в переменную welcome_text текст из элемента welcome_text_elt
        welcome_text = welcome_text_elt.text

        # с помощью assert проверяем, что ожидаемый текст совпадает с текстом на странице сайта

        self.assertEqual("Congratulations! You have successfully registered!", welcome_text, "Should be Congratulations! You have successfully registered!")


    def test_reg2(self):
        link2 = "https://suninjuly.github.io/registration2.html"
        browser = webdriver.Chrome()
        browser.get(link2)
        first_namme = browser.find_element(By.XPATH, "//input[@placeholder='Input your first name']")
        first_namme.send_keys("Ivan")
        last_name = browser.find_element(By.XPATH, "//input[@placeholder='Input your last name']")
        last_name.send_keys("Petrov")
        email = browser.find_element(By.XPATH, "//input[@placeholder='Input your email']")
        email.send_keys("Smolensk@mail.ru")
        phone = browser.find_element(By.XPATH, "//input[@placeholder='Input your phone:']")
        phone.send_keys("1234567")
        address = browser.find_element(By.XPATH, "//input[@placeholder='Input your address:']")
        address.send_keys("Kudrovo Evropeyskiy prospect 5")
        time.sleep(5)

        # Отправляем заполненную форму
        button = browser.find_element(By.CSS_SELECTOR, "button.btn")
        button.click()


        # Проверяем, что смогли зарегистрироваться
        # ждем загрузки страницы
        time.sleep(1)

        # находим элемент, содержащий текст
        welcome_text_elt = browser.find_element(By.TAG_NAME, "h1")
        # записываем в переменную welcome_text текст из элемента welcome_text_elt
        welcome_text = welcome_text_elt.text

        # с помощью assert проверяем, что ожидаемый текст совпадает с текстом на странице сайта

        self.assertEqual("Congratulations! You have successfully registered!", welcome_text, "Should be Congratulations! You have successfully registered!")


if __name__ == "__main__":
    unittest.main()
