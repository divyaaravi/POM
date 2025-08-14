from selenium.webdriver.common.by import By
from Utils.pom_utils import PomUtils


class DashboardPage:

    def profileIcon(self):
        profile_icon = PomUtils().driver.find_element(By.CLASS_NAME, "oxd-userdropdown-name")
        return profile_icon

    def logOut(self):
        logout = PomUtils().driver.find_element(By.XPATH, "//a[text()='Logout']")
        return logout

    def Quit(self):
        quit=PomUtils().driver.quit()
