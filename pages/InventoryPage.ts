import { Locator, Page } from '@playwright/test';

export type SortOption = 'az' | 'za' | 'lohi' | 'hilo';

export class InventoryPage {
  readonly page: Page;
  readonly productItems: Locator;
  readonly productNames: Locator;
  readonly productPrices: Locator;
  readonly sortDropdown: Locator;
  readonly cartBadge: Locator;
  readonly addToCartButtons: Locator;
  readonly removeFromCartButtons: Locator;
  readonly cartLink: Locator;

  constructor(page: Page) {
    this.page = page;
    this.productItems = page.locator('[data-test="inventory-item"]');
    this.productNames = page.locator('[data-test="inventory-item-name"]');
    this.productPrices = page.locator('[data-test="inventory-item-price"]');
    this.sortDropdown = page.locator('[data-test="product-sort-container"]');
    this.cartBadge = page.locator('[data-test="shopping-cart-badge"]');
    this.addToCartButtons = page.locator('[data-test^="add-to-cart-"]');
    this.removeFromCartButtons = page.locator('[data-test^="remove-"]');
    this.cartLink = page.locator('[data-test="shopping-cart-link"]');
  }

  async sortBy(option: SortOption) {
    await this.sortDropdown.selectOption(option);
  }

  async getProductNames(): Promise<string[]> {
    return this.productNames.allTextContents();
  }

  async getProductPrices(): Promise<number[]> {
    const priceTexts = await this.productPrices.allTextContents();
    return priceTexts.map((text) => parseFloat(text.replace('$', '')));
  }

  async addProductToCart(index: number) {
    // Scoped to the item container (not addToCartButtons directly): once an item
    // is added, its button's data-test flips to "remove-*", shrinking the
    // add-to-cart set and shifting the indices of any items after it.
    await this.productItems.nth(index).locator('button').click();
  }

  async removeProductFromCart(index: number) {
    await this.productItems.nth(index).locator('button').click();
  }

  async getCartBadgeCount(): Promise<number> {
    if ((await this.cartBadge.count()) === 0) {
      return 0;
    }
    const text = await this.cartBadge.textContent();
    return text ? parseInt(text, 10) : 0;
  }

  async goToCart() {
    await this.cartLink.click();
    await this.page.waitForURL(/cart\.html/);
  }
}
