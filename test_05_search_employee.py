from pages.login_page import LoginPage
from pages.employee_page import EmployeePage


def test_search_employee(page):
    login_page = LoginPage(page)
    employee_page = EmployeePage(page)

    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    login_page.enter_username("Admin")
    login_page.enter_password("admin123")
    login_page.click_login()

    page.get_by_role("link", name="PIM").click(no_wait_after=True)
    page.wait_for_url("**/pim/viewEmployeeList")

    employee_page.search_employee("rabin")
    employee_page.click_search()

    page.wait_for_timeout(5000)