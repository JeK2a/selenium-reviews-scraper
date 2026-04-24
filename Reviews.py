# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.action_chains import ActionChains

# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By


# selenium 4
# Chrome
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager

# Chromium
# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service as ChromiumService
# from webdriver_manager.chrome import ChromeDriverManager
# from webdriver_manager.core.os_manager import ChromeType





import time
import json

# from signal import signal, SIGPIPE, SIG_DFL, SIG_UNBLOCK, SIG_IGN, SIG_SETMASK
# # signal(SIGPIPE, SIG_UNBLOCK)
# signal(SIGPIPE,SIG_DFL)

class Reviews():
    def get_reviews():
        # driver = webdriver.Chrome()

        options = webdriver.ChromeOptions()
        driver = webdriver.Chrome(options=options)

        # service = Service(ChromeDriverManager().install())
        # driver = webdriver.Chrome(service=service)

        # executable_path = '/Users/mak/Downloads/chromedriver130/chromedriver'  # mac
        # executable_path = '/Users/mak/.wdm/drivers/chromedriver/mac64/130.0.6723.58/chromedriver-mac-arm64/chromedriver'

        # Add Path to Chrome Driver
        # driver = webdriver.Chrome(executable_path=executable_path)

        # driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
        # driver = webdriver.Chrome(
        #     service=ChromiumService(ChromeDriverManager(chrome_type=ChromeType.CHROMIUM).install()))

        driver.maximize_window()

        # driver.set_window_size(1920, 1080)

        # cmd  => brew update
        # cmd  => brew upgrade chromedriver
        # lock => unlock

        # spb
        # url = "https://yandex.ru/maps/org/fort/22363530966/reviews/?ll=30.449908%2C59.816655&mode=search&sll=30.436184%2C59.792151&sspn=0.237743%2C0.083106&tab=reviews&text=%D0%A4%D0%BE%D1%80%D1%82&z=12"
        url = "https://ya.ru/maps/org/fort/22363530966/reviews/?ll=30.449908%2C59.816655&mode=search&sll=30.436184%2C59.792151&sspn=0.237743%2C0.083106&tab=reviews&text=%D0%A4%D0%BE%D1%80%D1%82&z=12"
        # arm
        # url = "https://yandex.ru/maps/org/fort_td/232044066445/reviews/?ll=30.376908%2C59.799114&z=17";
        # url = "https://ya.ru/maps/org/fort_td/232044066445/reviews/?ll=30.376908%2C59.799114&z=17"

        print(url)

        driver.get(url)

        time.sleep(5)

        element = driver.find_elements(By.CSS_SELECTOR, '.rating-ranking-view')[0]
        element.click()

        time.sleep(1)

        element = driver.find_elements(By.CSS_SELECTOR, '.rating-ranking-view__popup-line')[1]
        element.click()

        time.sleep(3)

        count_elements = 0

        for x in range(10):
            elements = driver.find_elements(By.CSS_SELECTOR, '.business-reviews-card-view__review')
            if len(elements) == count_elements:
                print(str(x) + " - " + str(count_elements))
                print("break")
                break
            else:
                count_elements = len(elements)
                print(str(x) + " - " + str(count_elements))
                element = driver.find_element(By.CSS_SELECTOR, '.business-reviews-card-view__review:last-child')
                driver.execute_script("arguments[0].scrollIntoView();", element)
                time.sleep(5)

        elements_arr = []

        # driver.execute_script("""
        #    var l = document.getElementsByClassName("card-title-view__title")[0];
        #    l.parentNode.removeChild(l);
        # """)

        elements = driver.find_elements(By.CSS_SELECTOR, '.business-review-view__comment-expand')

        i = 0
        # time.sleep(5)

        for element in elements:
            # time.sleep(1)
            print(i)
            i+=1
            # driver.execute_script("arguments[0].scrollIntoView();", element)
            time.sleep(0.05)
            driver.execute_script("arguments[0].click();", element)
            # actions = ActionChains(driver)
            # actions.move_to_element(element).perform()
            # element.click()
            # time.sleep(1)


        # time.sleep(5)

        elements = driver.find_elements(By.CSS_SELECTOR, '.business-reviews-card-view__review')

        for element in elements:
            elements_arr.append(element.get_attribute('innerHTML'))

        json_str = json.dumps(elements_arr)

        driver.quit()
        print("Done")

        # return html
        return json_str