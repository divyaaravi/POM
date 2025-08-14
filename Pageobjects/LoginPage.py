from selenium.webdriver.common.by import By
from Utils.pom_utils import PomUtils

class LoginPage:

    def userName(self):
        username = PomUtils().driver.find_element(By.XPATH, "//input[@placeholder='Username']")
        return username

    def passWord(self):
        password = PomUtils().driver.find_element(By.XPATH, "//input[@placeholder='Password']")
        return password

    def subMit(self):
        submit = PomUtils().driver.find_element(By.XPATH, "//button[@type='submit']")
        return submit
