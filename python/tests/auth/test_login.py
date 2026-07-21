import re

from playwright.sync_api import Page, expect

from pages.login_page import LoginPage
from utils.test_data import (
    INVALID_CREDENTIALS_ERROR,
    LOCKED_OUT_ERROR,
    invalid_password,
    locked_out_user,
    standard_user,
)


class TestLogin:
    def test_logs_in_successfully_with_a_standard_user(
        self, page: Page, login_page: LoginPage
    ) -> None:
        login_page.login(standard_user["username"], standard_user["password"])

        expect(page).to_have_url(re.compile(r"inventory\.html"))

    def test_shows_an_error_when_logging_in_with_the_wrong_password(
        self, login_page: LoginPage
    ) -> None:
        login_page.login(standard_user["username"], invalid_password)

        expect(login_page.error_message).to_be_visible()
        expect(login_page.error_message).to_have_text(INVALID_CREDENTIALS_ERROR)

    def test_shows_a_lockout_error_for_a_locked_out_user(
        self, login_page: LoginPage
    ) -> None:
        login_page.login(locked_out_user["username"], locked_out_user["password"])

        expect(login_page.error_message).to_be_visible()
        expect(login_page.error_message).to_have_text(LOCKED_OUT_ERROR)
