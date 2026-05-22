import time

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

link = "https://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
BTN_ADD_TO_BASKET = ("xpath","//button[@class='btn btn-lg btn-primary btn-add-to-basket']")

def test_en_check(browser):
    browser.get(link)
    browser.find_element(*BTN_ADD_TO_BASKET)
    btn_text = browser.find_element(*BTN_ADD_TO_BASKET).text
    time.sleep(20)
    assert btn_text == "Add to basket"


def test_fr_check(browser):
    browser.get(link)
    browser.find_element(*BTN_ADD_TO_BASKET)
    btn_text = browser.find_element(*BTN_ADD_TO_BASKET).text
    time.sleep(20)
    assert btn_text == "Ajouter au panier"