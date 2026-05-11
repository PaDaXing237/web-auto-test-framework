import pytest
from config.config import BASE_URL


class TestSearch:
    def test_search_input_exists(self, page):
        page.goto(BASE_URL)
        assert page.is_visible("#search-input")
        assert page.is_visible("#search-btn")

    def test_search_shows_results(self, page):
        page.goto(BASE_URL)
        page.fill("#search-input", "pytest")
        page.click("#search-btn")
        assert page.is_visible("#search-results")

    def test_search_results_text(self, page):
        page.goto(BASE_URL)
        page.fill("#search-input", "自动化测试")
        page.click("#search-btn")
        assert "搜索结果" in page.text_content("#search-results")

    @pytest.mark.parametrize("keyword", [
        "",
        "a",
        "测试",
        "abc123!@#",
    ])
    def test_multiple_search_keywords(self, page, keyword):
        page.goto(BASE_URL)
        page.fill("#search-input", keyword)
        page.click("#search-btn")
        assert page.is_visible("#search-results")

    def test_search_results_hidden_initially(self, page):
        page.goto(BASE_URL)
        assert not page.is_visible("#search-results")

    def test_search_multiple_results(self, page):
        page.goto(BASE_URL)
        page.fill("#search-input", "pytest")
        page.click("#search-btn")
        count = page.locator("#search-results p").count()
        assert count > 0

    def test_search_result_items_count(self, page):
        page.goto(BASE_URL)
        page.fill("#search-input", "test")
        page.click("#search-btn")
        assert page.locator("#search-results p").count() == 2