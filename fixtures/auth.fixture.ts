import { test as base, type Page } from '@playwright/test';
import { LoginPage } from '../pages/LoginPage';
import { standardUser } from '../utils/testData';

type AuthFixtures = {
  loggedInPage: Page;
};

export const test = base.extend<AuthFixtures>({
  loggedInPage: async ({ page }, use) => {
    const loginPage = new LoginPage(page);
    await loginPage.goto();
    await loginPage.login(standardUser.username, standardUser.password);
    await page.waitForURL(/inventory\.html/);
    await use(page);
  },
});

export { expect } from '@playwright/test';
