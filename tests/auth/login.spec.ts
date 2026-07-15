import { expect, test } from '@playwright/test';
import { LoginPage } from '../../pages/LoginPage';
import {
  INVALID_CREDENTIALS_ERROR,
  LOCKED_OUT_ERROR,
  invalidPassword,
  lockedOutUser,
  standardUser,
} from '../../utils/testData';

test.describe('Login', () => {
  let loginPage: LoginPage;

  test.beforeEach(async ({ page }) => {
    loginPage = new LoginPage(page);
    await loginPage.goto();
  });

  test('logs in successfully with a standard user', async ({ page }) => {
    await loginPage.login(standardUser.username, standardUser.password);

    await expect(page).toHaveURL(/inventory\.html/);
  });

  test('shows an error when logging in with the wrong password', async () => {
    await loginPage.login(standardUser.username, invalidPassword);

    await expect(loginPage.errorMessage).toBeVisible();
    await expect(loginPage.errorMessage).toHaveText(INVALID_CREDENTIALS_ERROR);
  });

  test('shows a lockout error for a locked out user', async () => {
    await loginPage.login(lockedOutUser.username, lockedOutUser.password);

    await expect(loginPage.errorMessage).toBeVisible();
    await expect(loginPage.errorMessage).toHaveText(LOCKED_OUT_ERROR);
  });
});
