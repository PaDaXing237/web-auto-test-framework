import pytest
from config.config import BASE_URL


class TestApp:
    def test_page_loads(self, page):
        page.goto(BASE_URL)
        assert page.title() == "测试页面"

    def test_login_form_exists(self, page):
        page.goto(BASE_URL)
        assert page.is_visible("#username")
        assert page.is_visible("#password")
        assert page.is_visible("#login-btn")

    def test_login_error_shows(self, page):
        page.goto(BASE_URL)
        page.fill("#username", "wrong")
        page.fill("#password", "wrong")
        page.click("#login-btn")
        assert page.is_visible("#login-error")

    def test_login_error_text(self, page):
        page.goto(BASE_URL)
        page.fill("#username", "wrong")
        page.fill("#password", "wrong")
        page.click("#login-btn")
        error_text = page.text_content("#login-error")
        assert error_text == "用户名或密码错误"

    def test_password_masked(self, page):
        page.goto(BASE_URL)
        input_type = page.get_attribute("#password", "type")
        assert input_type == "password"

    @pytest.mark.parametrize("username,password", [
        ("", ""),
        ("a", "b"),
        ("  ", "  "),
        ("abc", "abc"),
    ])
    def test_multiple_invalid_logins(self, page, username, password):
        page.goto(BASE_URL)
        page.fill("#username", username)
        page.fill("#password", password)
        page.click("#login-btn")
        assert page.is_visible("#login-error")

    def test_login_error_hidden_initially(self, page):
        page.goto(BASE_URL)
        assert not page.is_visible("#login-error")

    def test_login_success(self, page):
        page.goto(BASE_URL)
        dialog_message = []
        def handle_dialog(d):
            dialog_message.append(d.message)
            d.accept()
        page.on("dialog", handle_dialog)
        page.fill("#username", "admin")
        page.fill("#password", "123456")
        page.click("#login-btn")
        page.wait_for_timeout(500)
        assert dialog_message == ["登录成功"]

    def test_login_form_placeholders(self, page):
        page.goto(BASE_URL)
        assert page.get_attribute("#username", "placeholder") == "用户名"
        assert page.get_attribute("#password", "placeholder") == "密码"
