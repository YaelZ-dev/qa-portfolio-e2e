from playwright.sync_api import Page, expect

from pages.inventory_page import InventoryPage


class TestInventory:
    def test_displays_all_6_products(self, logged_in_page: Page) -> None:
        inventory_page = InventoryPage(logged_in_page)

        expect(inventory_page.product_items).to_have_count(6)

    def test_sorting_by_price_low_to_high_reorders_products(
        self, logged_in_page: Page
    ) -> None:
        inventory_page = InventoryPage(logged_in_page)

        inventory_page.sort_by("lohi")

        prices = inventory_page.get_product_prices()
        assert prices == sorted(prices)

    def test_adding_an_item_updates_the_cart_badge_count(
        self, logged_in_page: Page
    ) -> None:
        inventory_page = InventoryPage(logged_in_page)

        assert inventory_page.get_cart_badge_count() == 0

        inventory_page.add_product_to_cart(0)

        expect(inventory_page.cart_badge).to_have_text("1")

    def test_removing_an_item_decrements_the_cart_badge_count(
        self, logged_in_page: Page
    ) -> None:
        inventory_page = InventoryPage(logged_in_page)

        inventory_page.add_product_to_cart(0)
        inventory_page.add_product_to_cart(1)
        expect(inventory_page.cart_badge).to_have_text("2")

        inventory_page.remove_product_from_cart(0)

        expect(inventory_page.cart_badge).to_have_text("1")
