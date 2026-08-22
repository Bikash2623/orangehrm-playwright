from pages.login_page import LoginPage
from pages.employee_page import EmployeePage


def test_add_employee(page):
    login_page = LoginPage(page)
    employee_page = EmployeePage(page)

    page.goto(
        "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login",
        wait_until="domcontentloaded",
        timeout=60000
    )

    login_page.enter_username("Admin")
    login_page.enter_password("admin123")
    login_page.click_login()

    page.get_by_role("link", name="PIM").click(no_wait_after=True)
    page.wait_for_url("**/pim/viewEmployeeList")

    page.get_by_role("button", name="Add").click()

    employee_page.enter_first_name("ayush")
    employee_page.enter_middle_name("Kumar")
    employee_page.enter_last_name("Mehta")
    employee_page.enter_employee_id("123456")
    employee_page.click_save()

    page.wait_for_timeout(5000)