from selenium import webdriver
from selenium.webdriver.common.by import By

browser = webdriver.Chrome()
link = "http://suninjuly.github.io/selects1.html"
browser.get(link)

try:
    x = browser.find_element(By.CSS_SELECTOR,"#num1").text
    y = browser.find_element(By.CSS_SELECTOR, "#num2").text
    summ = int(x) + int(y)

    elements = browser.find_elements(By.CSS_SELECTOR, "#dropdown option")
    for element in elements:
        select_num = element.get_attribute("value")
        if select_num.isdigit() and int(select_num) == summ:
            element.click()
            break

    browser.find_element(By.CSS_SELECTOR, "form button[type=submit]").click()

    alert = browser.switch_to.alert
    print(alert.text)
    alert.accept()
    browser.close()

finally:
    browser.quit()