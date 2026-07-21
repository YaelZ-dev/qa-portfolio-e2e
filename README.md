# E2E Test Automation Framework — Sauce Demo

![Tests](https://github.com/YaelZ-dev/qa-portfolio-e2e/actions/workflows/playwright.yml/badge.svg)

End-to-end test automation framework for the [Sauce Demo](https://www.saucedemo.com) e-commerce app. The primary suite is built with **pytest + Playwright (Python)**; the same ten scenarios are **also implemented in Playwright + TypeScript** (see [below](#also-implemented-in-typescript)). Every scenario runs across Chromium, Firefox and WebKit — **30 executions per run** — in GitHub Actions on every push.

📊 **[View the live test report](https://yaelz-dev.github.io/qa-portfolio-e2e/python/)** — published automatically to GitHub Pages after every run on `main`, including failed runs, so results are always inspectable.

## What this project demonstrates

- **Page Object Model** — locators and page actions live in dedicated page classes (`python/pages/`); tests read as scenarios, not selector code. UI changes are fixed in one place.
- **Fixture-based auth** — a `logged_in_page` fixture in `conftest.py` hands each test an already-authenticated session simply by naming it as a parameter. Pytest resolves it through fixture injection, so there's no per-test setup boilerplate.
- **Centralized test data** — credentials, checkout data and expected error strings live in `python/utils/test_data.py`; no hardcoded strings in tests.
- **Grounded locator strategy** — locators target the app's `data-test` hooks, verified against the real DOM. Add/remove buttons are matched by prefix (`[data-test^="add-to-cart-"]`) scoped inside stable product containers, because product names don't slugify predictably.
- **Cross-browser CI** — Chromium, Firefox and WebKit on every push. Failure retries are enabled **in CI only** (`--reruns 2`, passed in the workflow) so that flakiness stays visible while developing locally; traces are retained on failure and screenshots captured on failure.
- **Isolated tests, serial by design** — each test receives a fresh browser page via function-scoped fixtures and owns its own state, so tests can run in any order. Parallel execution (`pytest-xdist`) was deliberately skipped: for a 30-execution suite the runtime saving is marginal, and parallelism can mask test-isolation bugs.

## Test coverage

| Suite     | Tests | What it verifies |
|-----------|:-----:|------------------|
| Auth      | 3 | Successful login lands on inventory; wrong password shows the correct error; locked-out user shows the lockout error |
| Inventory | 4 | All 6 products render; price sort (low→high) reorders by **actual price values**, not dropdown state; cart badge increments on add and decrements on remove |
| Checkout  | 3 | Full purchase flow — cart contents verified by name and price, **item total independently recomputed** from product prices and checked against the displayed total (plus tax), through to order confirmation; form validation error on missing first name; cart persists across navigation |

## Notable bug caught by this suite

The original `add_product_to_cart(index)` clicked the *n*-th element of the flat `[data-test^="add-to-cart-"]` locator set. But when an item is added, its button's `data-test` flips to `remove-*` — so the set **shrinks by one on every add**, and successive index-based clicks silently added the *wrong* products. A test that merely counted cart items would have passed. The bug surfaced because the checkout test asserts on actual product **names and prices** and independently recomputes the expected total. The fix scopes each click inside `product_items.nth(index)` — a stable set of six regardless of cart state — and it retroactively corrected a latent bug in an earlier badge-count test that had been passing for the wrong reason.

**Takeaway:** counting elements verifies almost nothing; asserting on identity and independently computed values is what catches real bugs — including bugs in the test suite itself.

## Project structure

```
python/                   # primary suite — pytest + Playwright
├── tests/
│   ├── auth/             # login specs
│   ├── inventory/        # product list, sorting, cart badge specs
│   └── checkout/         # cart + checkout flow specs
├── pages/                # Page Object Model classes
├── utils/                # centralized test data
├── conftest.py           # fixtures (page setup, logged_in_page)
├── pytest.ini            # base URL, browser matrix, report, screenshots
└── requirements.txt      # pinned dependencies

tests/ · pages/ · fixtures/ · utils/ · playwright.config.ts
                          # TypeScript suite, at the repo root (see below)

.github/workflows/        # CI: run both suites + deploy both reports to Pages
```

## How to run

```bash
git clone https://github.com/YaelZ-dev/qa-portfolio-e2e.git
cd qa-portfolio-e2e/python
pip install -r requirements.txt
playwright install
pytest
```

Useful variants:

```bash
pytest tests/auth          # one suite
pytest --browser chromium  # a single browser
pytest --headed            # watch the browser run
pytest --reruns 2          # retry failures (what CI runs)
```

The HTML report lands at `python/report.html` after each run.

## Also implemented in TypeScript

The same ten scenarios are implemented in **Playwright + TypeScript** at the repo root, demonstrating the same patterns (Page Object Model, custom auth fixture, grounded locators, cross-browser CI) across both ecosystems.

📊 [View the live TypeScript test report](https://yaelz-dev.github.io/qa-portfolio-e2e/)

```bash
cd qa-portfolio-e2e
npm ci
npx playwright install
npx playwright test
```

## Tech

Python · pytest · pytest-playwright · Playwright · TypeScript · GitHub Actions · GitHub Pages