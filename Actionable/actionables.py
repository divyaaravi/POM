from Pageobjects.LoginPage import LoginPage
from Pageobjects.EmpManagement import EmpManagement
from Pageobjects.Dashboard import DashboardPage

class Actions:

    def test_data(self):
        LoginPage().userName().send_keys('Admin')

        LoginPage().passWord().send_keys('admin123')
        LoginPage().subMit().click()

        employees = [
            ("Barney", "Stinson", "emp_007"),
            ("Lily", "Aldrin", "emp_008"),
            ("Hee", "Chan", "emp_010")
        ]

        for first, last, emp_id in employees:
            EmpManagement().pimTab()
            EmpManagement().addEmp().click()
            EmpManagement().firstName().send_keys(first)
            EmpManagement().LastName().send_keys(last)
            EmpManagement().empId()
            EmpManagement().empId().send_keys(emp_id)
            EmpManagement().saveBtn().click()
            EmpManagement().pimTab()

        for first, last, emp_id in employees:
            EmpManagement().EmployeeList().click()
            EmpManagement().scroll_and_verify_employee(emp_id,first,last)

        DashboardPage().profileIcon().click()
        DashboardPage().logOut().click()
        DashboardPage().Quit()
