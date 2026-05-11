# Web 自动化测试框架

基于 **Python + Pytest + Playwright** 的 Web 自动化测试框架，采用 Page Object Model 设计模式。

## 技术栈

- **Python 3** — 编程语言
- **Pytest** — 测试框架（参数化、fixture）
- **Playwright** — 浏览器自动化（自动等待，无需 time.sleep）
- **Page Object Model** — 设计模式

## 项目结构

```
├── pages/          # 页面对象（元素定位 + 操作封装）
│   ├── base_page.py
│   └── login_page.py
├── tests/          # 测试用例
│   ├── conftest.py # fixture + 失败截图
│   ├── test_login.py
│   └── test_search.py
├── config/         # 配置文件
│   └── config.py
└── leetcode/       # 算法练习
    ├── two_sum.py
    └── valid_parentheses.py
```

## 快速运行

```bash
pip install -r requirements.txt
pytest -v
```

## 测试覆盖

- **登录功能**：成功登录、空用户名/密码、错误密码、弹窗处理、placeholder 验证（9 条）
- **搜索功能**：正常搜索、空搜索、特殊字符、结果数量验证（7 条）
- 总计 **16+ 条**自动化用例

## 特点

- 失败自动截图（`screenshots/` 目录）
- 参数化测试（`@pytest.mark.parametrize`）
- Playwright 自动等待元素可见
- 浏览器生命周期由 pytest fixture 管理
