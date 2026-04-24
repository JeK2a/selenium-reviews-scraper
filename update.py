# https://pypi.org/project/chromedriver-py/118.0.5993.70/
# pip install chromedriver-py
# example for chrome version 88
# pip install chromedriver-py==88.0.4324.96

# from selenium import webdriver
# from chromedriver_py import binary_path # this will get you the path variable
#
# svc = webdriver.ChromeService(executable_path=binary_path)
# driver = webdriver.Chrome(service=svc)
#
# # deprecated but works in older selenium versions
# # driver = webdriver.Chrome(executable_path=binary_path)
# driver.get("http://www.python.org")
# assert "Python" in driver.title

# import chromedriver_autoinstaller
# from selenium import webdriver
#
# opt = webdriver.ChromeOptions()
# opt.add_argument("--start-maximized")
#
# chromedriver_autoinstaller.install()
# driver = webdriver.Chrome(options=opt)
# driver.get('https://stackoverflow.com/')





# from selenium import webdriver
# import chromedriver_autoinstaller
#
# chromedriver_autoinstaller.install()  # Check if the current version of chromedriver exists
#                                       # and if it doesn't exist, download it automatically,
#                                       # then add chromedriver to path
#
# driver = webdriver.Chrome()
# driver.get("http://www.python.org")
# assert "Python" in driver.title





# selenium 4
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
service=Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.get("http://www.python.org")
assert "Python" in driver.title