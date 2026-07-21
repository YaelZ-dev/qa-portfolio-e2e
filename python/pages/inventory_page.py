import re
from typing import Literal

from playwright.sync_api import Locator, Page

SortOption = Literal["az", "za", "lohi", "hilo"]


class InventoryPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.product_items: Locator = page.locator('[data-test="inventory-item"]')
        self.product_names: Locator = page.locator('[data-test="inventory-item-name"]')
        self.product_prices: Locator = page.locator('[data-test="inventory-item-price"]')
        self.sort_dropdown: Locator = page.locator('[data-test="product-sort-container"]')
        self.cart_badge: Locator = page.locator('[data-test="shopping-cart-badge"]')
        self.add_to_cart_buttons: Locator = page.locator('[data-test^="add-to-cart-"]')
        self.remove_from_cart_buttons: Locator = page.locator('[data-test^="remove-"]')
        self.cart_link: Locator = page.locator('[data-test="shopping-cart-link"]')

    def sort_by(self, option: SortOption) -> None:
        self.sort_dropdown.select_option(option)

    def get_product_names(self) -> list[str]:
        return self.product_names.all_text_contents()

    def get_product_prices(self) -> list[float]:
        price_texts = self.product_prices.all_text_contents()
        return [float(text.replace("$", "")) for text in price_texts]

    def add_product_to_cart(self, index: int) -> None:
        # Scoped to the item container (not add_to_cart_buttons directly): once an
        # item is added, its button's data-test flips to "remove-*", shrinking the
        # add-to-cart set and shifting the indices of any items after it.
        self.product_items.nth(index).locator("button").click()

    def remove_product_from_cart(self, index: int) -> None:
        self.product_items.nth(index).locator("button").click()

    def get_cart_badge_count(self) -> int:
        if self.cart_badge.count() == 0:
            return 0
        text = self.cart_badge.text_content()
        return int(text) if text else 0

    def go_to_cart(self) -> None:
        self.cart_link.click()
        self.page.wait_for_url(re.compile(r"cart\.html"))
