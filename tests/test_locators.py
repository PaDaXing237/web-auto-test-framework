from operator import truediv

import pytest
from config.config import BASE_URL

def test_get_by_placeholder(page):
    page.goto(BASE_URL)
    username=page.get_by_placeholder("用户名")
    username.fill("admin")
    assert username.input_value() == "admin"

def test_get_by_role(page):
    page.goto(BASE_URL)
    but_name=page.get_by_role("button",name="登录")
    assert but_name.is_visible()

def test_get_by_text(page):
    page.goto(BASE_URL)
    title=page.get_by_text("测试页面")
    assert title.is_visible()

def test_search_without_wait(page):
    page.goto(BASE_URL)
    page.get_by_role("button",name="搜索").click()
    results=page.locator("#search-results")
    results.wait_for()
    assert results.is_visible()

def test_screenshot(page):
      page.goto(BASE_URL)
      page.get_by_role("button", name="搜索").click()
      page.locator("#search-results").wait_for()

      # 1. 全屏截图
      page.screenshot(path="screenshots/full_page.png")

      # 2. 元素截图
      page.locator("#search-results").screenshot(path="screenshots/results.png")

      # 3. 整页滚动截图
      page.screenshot(path="screenshots/full_scroll.png",full_page=True)