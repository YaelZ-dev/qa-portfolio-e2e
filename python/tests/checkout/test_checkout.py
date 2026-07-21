import pytest
from playwright.sync_api import Page, expect

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from utils.test_data import FIRST_NAME_REQUIRED_ERROR, checkout_info


class TestCheckout:
    def test_completes_the_full_happy_path_from_cart_to_order_confirmation(
        self, logged_in_page: Page
    ) -> None:
        inventory_page = InventoryPage(logged_in_page)
        cart_page = CartPage(logged_in_page)
        checkout_page = CheckoutPage(logged_in_page)

        expected_names = inventory_page.get_product_names()[:2]
        expected_prices = inventory_page.get_product_prices()[:2]

        inventory_page.add_product_to_cart(0)
        inventory_page.add_product_to_cart(1)
        inventory_page.go_to_cart()

        expect(cart_page.cart_items).to_have_count(2)
        assert cart_page.get_item_names() == expected_names
        assert cart_page.get_item_prices() == expected_prices

        cart_page.checkout()
        checkout_page.fill_info(
            checkout_info["first_name"],
            checkout_info["last_name"],
            checkout_info["postal_code"],
        )
        checkout_page.continue_to_overview()

        expected_item_total = sum(expected_prices)
        item_total = checkout_page.get_item_total()
        tax = checkout_page.get_tax()
        total = checkout_page.get_total()

        assert item_total == pytest.approx(expected_item_total, abs=0.01)
        assert total == pytest.approx(item_total + tax, abs=0.01)

        checkout_page.finish()

        expect(checkout_page.confirmation_header).to_be_visible()
        expect(checkout_page.confirmation_header).to_have_text("Thank you for your order!")

    def test_shows_an_error_when_continuing_with_an_empty_first_name(
        self, logged_in_page: Page
    ) -> None:
        inventory_page = InventoryPage(logged_in_page)
        cart_page = CartPage(logged_in_page)
        checkout_page = CheckoutPage(logged_in_page)

        inventory_page.add_product_to_cart(0)
        inventory_page.go_to_cart()
        cart_page.checkout()

        checkout_page.fill_info("", checkout_info["last_name"], checkout_info["postal_code"])
        checkout_page.continue_to_overview()

        expect(checkout_page.error_message).to_be_visible()
        error_message = checkout_page.get_error_message()
        assert error_message is not None
        assert FIRST_NAME_REQUIRED_ERROR in error_message

    def test_keeps_the_cart_badge_count_after_returning_from_the_cart_via_continue_shopping(
        self, logged_in_page: Page
    ) -> None:
        inventory_page = InventoryPage(logged_in_page)
        cart_page = CartPage(logged_in_page)

        inventory_page.add_product_to_cart(0)
        inventory_page.go_to_cart()
        cart_page.continue_shopping()

        expect(inventory_page.cart_badge).to_have_text("1")
