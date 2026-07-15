import { expect, test } from '../../fixtures/auth.fixture';
import { CartPage } from '../../pages/CartPage';
import { CheckoutPage } from '../../pages/CheckoutPage';
import { InventoryPage } from '../../pages/InventoryPage';
import { FIRST_NAME_REQUIRED_ERROR, checkoutInfo } from '../../utils/testData';

test.describe('Checkout', () => {
  test('completes the full happy path from cart to order confirmation', async ({ loggedInPage }) => {
    const inventoryPage = new InventoryPage(loggedInPage);
    const cartPage = new CartPage(loggedInPage);
    const checkoutPage = new CheckoutPage(loggedInPage);

    const expectedNames = (await inventoryPage.getProductNames()).slice(0, 2);
    const expectedPrices = (await inventoryPage.getProductPrices()).slice(0, 2);

    await inventoryPage.addProductToCart(0);
    await inventoryPage.addProductToCart(1);
    await inventoryPage.goToCart();

    await expect(cartPage.cartItems).toHaveCount(2);
    expect(await cartPage.getItemNames()).toEqual(expectedNames);
    expect(await cartPage.getItemPrices()).toEqual(expectedPrices);

    await cartPage.checkout();
    await checkoutPage.fillInfo(checkoutInfo.firstName, checkoutInfo.lastName, checkoutInfo.postalCode);
    await checkoutPage.continueToOverview();

    const expectedItemTotal = expectedPrices.reduce((sum, price) => sum + price, 0);
    const itemTotal = await checkoutPage.getItemTotal();
    const tax = await checkoutPage.getTax();
    const total = await checkoutPage.getTotal();

    expect(itemTotal).toBeCloseTo(expectedItemTotal, 2);
    expect(total).toBeCloseTo(itemTotal + tax, 2);

    await checkoutPage.finish();

    await expect(checkoutPage.confirmationHeader).toBeVisible();
    await expect(checkoutPage.confirmationHeader).toHaveText('Thank you for your order!');
  });

  test('shows an error when continuing with an empty first name', async ({ loggedInPage }) => {
    const inventoryPage = new InventoryPage(loggedInPage);
    const cartPage = new CartPage(loggedInPage);
    const checkoutPage = new CheckoutPage(loggedInPage);

    await inventoryPage.addProductToCart(0);
    await inventoryPage.goToCart();
    await cartPage.checkout();

    await checkoutPage.fillInfo('', checkoutInfo.lastName, checkoutInfo.postalCode);
    await checkoutPage.continueToOverview();

    await expect(checkoutPage.errorMessage).toBeVisible();
    expect(await checkoutPage.getErrorMessage()).toContain(FIRST_NAME_REQUIRED_ERROR);
  });

  test('keeps the cart badge count after returning from the cart via continue shopping', async ({
    loggedInPage,
  }) => {
    const inventoryPage = new InventoryPage(loggedInPage);
    const cartPage = new CartPage(loggedInPage);

    await inventoryPage.addProductToCart(0);
    await inventoryPage.goToCart();
    await cartPage.continueShopping();

    await expect(inventoryPage.cartBadge).toHaveText('1');
  });
});
