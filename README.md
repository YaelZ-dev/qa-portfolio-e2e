# E2E Test Automation Framework — Sauce Demo

![Playwright Tests](https://github.com/YaelZ-dev/qa-portfolio-e2e/actions/workflows/playwright.yml/badge.svg)

End-to-end test automation framework for the [Sauce Demo](https://www.saucedemo.com) e-commerce app, built with **Playwright + TypeScript**. Ten scenarios run across Chromium, Firefox and WebKit — **30 executions per run** — in GitHub Actions on every push.

📊 **[View the live test report](https://YaelZ-dev.github.io/qa-portfolio-e2e/)** — published automatically to GitHub Pages after every run on `main`, including failed runs, so results are always inspectable.

## What this project demonstrates

- **Page Object Model** — locators and page actions live in dedicated page classes (`pages/`); specs read as scenarios, not selector code. UI changes are fixed in one place.
- **Custom auth fixture** — `loggedInPage` extends Playwright's `test` to hand each test an already-authenticated session, keeping the suite fast and DRY.
- **Centralized test data** — credentials, checkout data and expected error strings live in `utils/testData.ts`; no hardcoded strings in specs.
- **Grounded locator strategy** — locators target the app's `data-test` hooks, verified against the real DOM. Add/remove buttons are matched by prefix (`[data-test^="add-to-cart-"]`) scoped inside stable product containers, because product names don't slugify predictably.
- **Cross-browser CI** — Chromium, Firefox and WebKit on every push, with retries enabled in CI only (`retries: process.env.CI ? 2 : 0`), traces captured on first retry, and screenshots on failure.
- **Fully parallel and isolated** — `fullyParallel: true`; every test owns its state and can run in any order.

## Test coverage

| Suite     | Tests | What it verifies |
|-----------|:-----:|------------------|
| Auth      | 3 | Successful login lands on inventory; wrong password shows the correct error; locked-out user shows the lockout error |
| Inventory | 4 | All 6 products render; price sort (low→high) reorders by **actual price values**, not dropdown state; cart badge increments on add and decrements on remove |
| Checkout  | 3 | Full purchase flow — cart contents verified by name and price, **item total independently recomputed** from product prices and checked against the displayed total (plus tax), through to order confirmation; form validation error on missing first name; cart persists across navigation |

## Notable bug caught by this suite

The original `addProductToCart(index)` clicked the *n*-th element of the flat `[data-test^="add-to-cart-"]` locator set. But when an item is added, its button's `data-test` flips to `remove-*` — so the set **shrinks by one on every add**, and successive index-based clicks silently added the *wrong* products. A test that merely counted cart items would have passed. The bug surfaced because the checkout test asserts on actual product **names and prices** and recomputes the expected total itself. The fix scopes each click inside `productItems.nth(index)` — a stable set of six regardless of cart state — and it retroactively corrected a latent bug in an earlier badge-count test that had been passing for the wrong reason.

**Takeaway:** counting elements verifies almost nothing; asserting on identity and independently computed values is what catches real bugs — including bugs in the test framework itself.

## Project structure

```
├── tests/
│   ├── auth/          # login/logout specs
│   ├── inventory/     # product list, sorting, cart badge specs
│   └── checkout/      # cart + checkout flow specs
├── pages/             # Page Object Model classes
├── fixtures/          # custom fixtures (loggedInPage)
├── utils/             # centralized test data
├── playwright.config.ts
└── .github/workflows/ # CI: test + deploy report to Pages
```

## How to run

```bash
git clone https://github.com/YaelZ-dev/qa-portfolio-e2e.git
cd qa-portfolio-e2e
npm ci
npx playwright install
npx playwright test
```

Useful variants:

```bash
npx playwright test tests/auth     # one suite
npx playwright test --ui           # interactive UI mode
npx playwright show-report         # open the local HTML report
```

### Python (pytest) port

An in-progress pytest + pytest-playwright port of this suite lives in [`python/`](python/).

```bash
cd python
pip install -r requirements.txt
playwright install
pytest
```

Useful variants:

```bash
pytest tests/auth      # one suite
pytest --reruns 2      # retry failures (what CI runs)
```

The HTML report lands at `python/report.html` after each run. On pushes to `main`, CI publishes it alongside the TypeScript report at **[/python/](https://YaelZ-dev.github.io/qa-portfolio-e2e/python/)**.

## Tech

Playwright · TypeScript · GitHub Actions · GitHub Pages
