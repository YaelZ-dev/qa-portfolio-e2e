import re

import pytest
from playwright.sync_api import Page

from pages.login_page import LoginPage
from utils.test_data import standard_user


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    login_page = LoginPage(page)
    login_page.goto()
    return login_page


@pytest.fixture
def logged_in_page(page: Page) -> Page:
    login_page = LoginPage(page)
    login_page.goto()
    login_page.login(standard_user["username"], standard_user["password"])
    page.wait_for_url(re.compile(r"inventory\.html"))
    return page
