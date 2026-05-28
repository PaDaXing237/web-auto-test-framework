import pytest
from pages.baidu_page import BaiduPage


@pytest.fixture
def baidu_page(page):
    bd =BaiduPage(page)
    bd.goto()
    return bd

def test_baidu_title(baidu_page):
    assert "百度" in baidu_page.page.title