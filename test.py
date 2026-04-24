from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By

# from selenium.webdriver.chrome.service import Service
# from webdriver_manager.chrome import ChromeDriverManager
# driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

import time


# Main Function
if __name__ == '__main__':
    # options = webdriver.ChromeOptions()
    # options.add_argument("--start-maximized")
    # options.add_argument('--log-level=3')

    # Provide the path of chromedriver present on your system.
    # driver = webdriver.Chrome(executable_path="chromedriver",
    #                           chrome_options=options)
    driver = webdriver.Chrome()
    driver.maximize_window()


    # driver.set_window_size(1920, 1080)

    # driver.get("https://www.lambdatest.com")
    driver.get("https://yandex.ru/maps/org/fort/22363530966/reviews/?ll=30.449908%2C59.816655&mode=search&sll=30.436184%2C59.792151&sspn=0.237743%2C0.083106&tab=reviews&text=%D0%A4%D0%BE%D1%80%D1%82&z=12")
    # email_form = driver.find_element(By.CLASS_NAME, "business-review-view__info")
    # capture_path = '/Users/mak/Downloads/your_desired_filename.png'
    # driver.save_screenshot(capture_path)

    # JavascriptExecutor js = (JavascriptExecutor) driver;

    # js.executeScript("window.scrollTo(0, document.body.scrollHeight)");
    time.sleep(5)

    search_field = driver.find_element(By.CLASS_NAME, 'input__control')

    search_field.send_keys('start')

    # driver.find_element(By.TAG_NAME, 'body').send_keys(Keys.END)
    # element = driver.find_element(By.CLASS_NAME, 'business-reviews-card-view__reviews-container');

    # print(element)
    # print(element.text)
    # .send_keys(Keys.END)
    # driver.find_element(By.LINK_TEXT, '<div data-chunk="reviews" data-ssr-uid="6-2-1">').send_keys(Keys.END)

    # niagara_falls = driver.find_element_by_link_text('Niagara Falls')
    for x in range(10):
        search_field.send_keys(x)
        element = driver.find_element(By.CSS_SELECTOR, '.business-reviews-card-view__review:last-child')
        driver.execute_script("arguments[0].scrollIntoView();", element)
        time.sleep(5)

    time.sleep(5)

    # driver.execute_script("window.scrollTo(0,document.body.scrollHeight)")
    # driver.execute_script("console.log($('.business-summary-rating').length);")


    search_field.send_keys('end')

    time.sleep(20)

    # time.sleep(60)

    # driver.close()
    driver.quit()
    print("Done")