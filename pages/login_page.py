from pages.base_page import BasePage
from config.config import BASE_URL


class LoginPage(BasePage):
    USERNAME = "#login_field"
    PASSWORD = "#password"
    SUBMIT = "input[type='submit']"
    ERROR = ".js-flash-alert"

    def goto(self):
        self.navigate(BASE_URL)

    def login(self, username: str, password: str):
        self.fill(self.USERNAME, username)
        self.page.evaluate(
            "document.querySelector('#password').removeAttribute('disabled')"
        )
        self.fill(self.PASSWORD, password)
        self.click(self.SUBMIT)

    def get_error(self) -> str:
        return self.get_text(self.ERROR)
