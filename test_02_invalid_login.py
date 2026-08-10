import pytest
from pages.login_page import LoginPage


@pytest.mark.parametrize("username,password", [
    ("Admin", "wrongpassword"),
    ("WrongUser", "admin123"),
    ("WrongUser", "wrongpassword"),
])
def test_invalid_login(page, username, password):
    login_page = LoginPage(page)

    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    page.locator("input[name='username']").wait_for()

    login_page.enter_username(username)
    login_page.enter_password(password)

    login_page.click_login()

    error_message = login_page.get_error_message()

    page.screenshot(
        path=f"invalid_login_{username}_{password}.png"
    )

    print("Error message:", error_message)

    assert error_message == "Invalid credentials"

    page.wait_for_timeout(3000)