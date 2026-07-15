import { expect, test } from '../../fixtures/auth.fixture';
import { InventoryPage } from '../../pages/InventoryPage';

test.describe('Inventory', () => {
  test('displays all 6 products', async ({ loggedInPage }) => {
    const inventoryPage = new InventoryPage(loggedInPage);

    await expect(inventoryPage.productItems).toHaveCount(6);
  });

  test('sorting by price low to high reorders products', async ({ loggedInPage }) => {
    const inventoryPage = new InventoryPage(loggedInPage);

    await inventoryPage.sortBy('lohi');

    const prices = await inventoryPage.getProductPrices();
    const sortedPrices = [...prices].sort((a, b) => a - b);
    expect(prices).toEqual(sortedPrices);
  });

  test('adding an item updates the cart badge count', async ({ loggedInPage }) => {
    const inventoryPage = new InventoryPage(loggedInPage);

    expect(await inventoryPage.getCartBadgeCount()).toBe(0);

    await inventoryPage.addProductToCart(0);

    await expect(inventoryPage.cartBadge).toHaveText('1');
  });

  test('removing an item decrements the cart badge count', async ({ loggedInPage }) => {
    const inventoryPage = new InventoryPage(loggedInPage);

    await inventoryPage.addProductToCart(0);
    await inventoryPage.addProductToCart(1);
    await expect(inventoryPage.cartBadge).toHaveText('2');

    await inventoryPage.removeProductFromCart(0);

    await expect(inventoryPage.cartBadge).toHaveText('1');
  });
});
