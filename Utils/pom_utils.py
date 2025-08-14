from selenium import webdriver
from selenium.webdriver.chrome.service import Service

class PomUtils:
    chrome_executable_path = r'C:/Users/rsant/Documents/Browser/chromedriver.exe'
    chrome_service = Service(executable_path=chrome_executable_path)
    chrome_options = webdriver.ChromeOptions()
    driver = webdriver.Chrome(service=chrome_service, options=chrome_options)
    driver.maximize_window()
    driver.implicitly_wait(10)

    test_site = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
    driver.get(test_site)
    driver.maximize_window()

