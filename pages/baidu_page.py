from pages.base_page import BasePage
from config.config import BASE_URL


class BaiduPage(BasePage):
    SEARCH_INPUT = "#kw"
    SEARCH_BUTTON = "#su"
    RESULTS = "#content_left"

    def goto(self):
        self.navigate(BASE_URL)

    def search(self, keyword: str):
        self.fill(self.SEARCH_INPUT, keyword)
        self.click(self.SEARCH_BUTTON)

    def has_results(self) -> bool:
        return self.is_visible(self.RESULTS)
