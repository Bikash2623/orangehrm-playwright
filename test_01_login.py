from pages.login_page import LoginPage
def test_valid_login(page):
    login_page = LoginPage(page)
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    page.locator("input[name='username']").wait_for()

    login_page.enter_username("Admin")
    login_page.enter_password("admin123")

    login_page.click_login()

    page.wait_for_url("**/dashboard/**")

    assert "dashboard" in page.url.lower()

    print("Login test PASSED")
      
    page.wait_for_timeout(5000)