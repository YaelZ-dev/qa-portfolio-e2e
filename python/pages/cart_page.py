import re

from playwright.sync_api import Locator, Page


class CartPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.cart_items: Locator = page.locator('[data-test="inventory-item"]')
        self.item_names: Locator = page.locator('[data-test="inventory-item-name"]')
        self.item_prices: Locator = page.locator('[data-test="inventory-item-price"]')
        self.remove_buttons: Locator = page.locator('[data-test^="remove-"]')
        self.checkout_button: Locator = page.locator('[data-test="checkout"]')
        self.continue_shopping_button: Locator = page.locator(
            '[data-test="continue-shopping"]'
        )

    def get_item_names(self) -> list[str]:
        return self.item_names.all_text_contents()

    def get_item_prices(self) -> list[float]:
        price_texts = self.item_prices.all_text_contents()
        return [float(text.replace("$", "")) for text in price_texts]

    def remove_item(self, index: int) -> None:
        self.remove_buttons.nth(index).click()

    def checkout(self) -> None:
        self.checkout_button.click()
        self.page.wait_for_url(re.compile(r"checkout-step-one\.html"))

    def continue_shopping(self) -> None:
        self.continue_shopping_button.click()
        self.page.wait_for_url(re.compile(r"inventory\.html"))
