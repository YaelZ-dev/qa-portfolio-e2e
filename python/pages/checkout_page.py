import re

from playwright.sync_api import Locator, Page


class CheckoutPage:
    def __init__(self, page: Page) -> None:
        self.page = page

        # Step one: information form
        self.first_name_input: Locator = page.locator('[data-test="firstName"]')
        self.last_name_input: Locator = page.locator('[data-test="lastName"]')
        self.postal_code_input: Locator = page.locator('[data-test="postalCode"]')
        self.continue_button: Locator = page.locator('[data-test="continue"]')
        self.error_message: Locator = page.locator('[data-test="error"]')

        # Step two: overview
        self.item_total_label: Locator = page.locator('[data-test="subtotal-label"]')
        self.tax_label: Locator = page.locator('[data-test="tax-label"]')
        self.total_label: Locator = page.locator('[data-test="total-label"]')
        self.finish_button: Locator = page.locator('[data-test="finish"]')

        # Complete: order confirmation
        self.confirmation_header: Locator = page.locator('[data-test="complete-header"]')
        self.confirmation_text: Locator = page.locator('[data-test="complete-text"]')

    def fill_info(self, first_name: str, last_name: str, postal_code: str) -> None:
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.postal_code_input.fill(postal_code)

    def continue_to_overview(self) -> None:
        self.continue_button.click()

    def get_error_message(self) -> str | None:
        return self.error_message.text_content()

    def get_item_total(self) -> float:
        text = self.item_total_label.text_content()
        return float((text or "").replace("Item total: $", ""))

    def get_tax(self) -> float:
        text = self.tax_label.text_content()
        return float((text or "").replace("Tax: $", ""))

    def get_total(self) -> float:
        text = self.total_label.text_content()
        return float((text or "").replace("Total: $", ""))

    def finish(self) -> None:
        self.finish_button.click()
        self.page.wait_for_url(re.compile(r"checkout-complete\.html"))
