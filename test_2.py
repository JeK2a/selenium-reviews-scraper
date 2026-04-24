import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

# from webdriver_manager.chrome import ChromeDriverManager


# driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver = webdriver.Chrome()
# driver.get("https://www.python.org/")
driver.get("https://yandex.ru/maps/org/fort/22363530966/reviews/?ll=30.449908%2C59.816655&mode=search&sll=30.436184%2C59.792151&sspn=0.237743%2C0.083106&tab=reviews&text=%D0%A4%D0%BE%D1%80%D1%82&z=12")

time.sleep(2)


# 👇️ using find_element method 👇️
search_field = driver.find_element(By.CLASS_NAME, 'input__control')

search_field.send_keys('for loop')

search_field.submit()

time.sleep(20)

# driver.close()