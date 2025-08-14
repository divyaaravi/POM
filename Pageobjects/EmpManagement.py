import time
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from Utils.pom_utils import PomUtils


class EmpManagement:

    def pimTab(self):
        driver=PomUtils().driver
        pim_locator = (By.XPATH, "//span[text()='PIM']")
        pim = WebDriverWait(driver, 10).until(EC.presence_of_element_located(pim_locator))
        ActionChains(driver).move_to_element(pim).click().perform()

    def addEmp(self):
        add_btn = PomUtils().driver.find_element(By.XPATH, "//button[@class='oxd-button oxd-button--medium oxd-button--secondary']")
        return add_btn

    def firstName(self):
        first_name = PomUtils().driver.find_element(By.NAME, "firstName")
        return first_name

    def LastName(self):
        last_name = PomUtils().driver.find_element(By.NAME, "lastName")
        return last_name

    def empId(self):
        emp_id=PomUtils().driver.find_element(By.XPATH,"//*[@id='app']/div[1]/div[2]/div[2]/div/div/form/div[1]/div[2]/div[1]/div[2]/div/div/div[2]/input")
        emp_id.send_keys(Keys.CONTROL, 'a')  # Ctrl + A to select all
        emp_id.send_keys(Keys.DELETE)
        return emp_id

    def saveBtn(self):
        save_btn = PomUtils().driver.find_element(By.XPATH, "//button[@type='submit']")
        return save_btn

    def empNameSearch(self):
        emp_name_search = PomUtils().driver.find_element(By.XPATH, "//body[1]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/div[2]/form[1]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/input[1]")
        return emp_name_search

    def EmployeeList(self):
        emp_list=PomUtils().driver.find_element(By.XPATH,"//li[@class='oxd-topbar-body-nav-tab --visited']")
        return emp_list

    def scroll_and_verify_employee(self, emp_id,first,last):
        driver = PomUtils().driver
        next_button = (By.XPATH, "//button[@class='oxd-pagination-page-item oxd-pagination-page-item--previous-next']")

        while True:
            time.sleep(10)
            rows = driver.find_elements(By.XPATH, "//div[contains(@class,'oxd-table-row')]")

            for row in rows:
                if emp_id.strip().lower() in row.text.strip().lower():
                    ActionChains(driver).move_to_element(row).perform()
                    print(f"Found: {emp_id}")

                    row_cells = row.find_elements(By.CLASS_NAME, "oxd-table-cell")
                    if len(row_cells) >= 4:
                        first_text = row_cells[2].text.strip().lower()
                        last_text = row_cells[3].text.strip().lower()
                        print(f"Name: {first_text} {last_text}")

                        if first.strip().lower() == first_text and last.strip().lower() == last_text:
                            print(f"Name Verified: {first_text} {last_text}")
                            return True
                        else:
                            print(f" Name mismatch")
                            return False

            try:
                next_btn = WebDriverWait(driver, 5).until(EC.element_to_be_clickable(next_button))
                if "disabled" in next_btn.get_attribute("class"):
                    break
                next_btn.click()
                WebDriverWait(driver, 5).until(EC.staleness_of(rows[0]))
            except:
                break

        print(f"Not Found: {emp_id}")
        return False