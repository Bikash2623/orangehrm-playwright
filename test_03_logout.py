from pages.login_page import LoginPage


def test_logout(page):
    login_page = LoginPage(page)

    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    page.locator("input[name='username']").wait_for()

    login_page.enter_username("Admin")
    login_page.enter_password("admin123")
    login_page.click_login()

    # Open the profile menu
    page.get_by_alt_text("profile picture").click()

    # Click Logout
    login_page.click_logout()
    page.wait_for_timeout(3000)

    # Verify that the login page is displayed
    page.locator("input[name='username']").wait_for()

    assert page.locator("input[name='username']").is_visible()