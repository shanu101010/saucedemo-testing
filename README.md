# SauceDemo Testing Project

Manual and automated testing of [SauceDemo](https://www.saucedemo.com), a practice e-commerce site.

**Tools:** Python, Playwright, pytest, Jupyter

## What I tested
- Login with a wrong password
- Checkout: required fields, invalid details, empty cart, successful order
- Price sorting and product images (`standard_user` and `problem_user`)
- Item total calculation

## Results
13 automated tests: **9 passed, 4 failed**. The failures are defects found in the site.

The first 4 tests were also run with Pixel 5 mobile emulation (2 passed, 2 failed).

## Defects found
| # | Defect | User | Severity |
|---|---|---|---|
| 1 | Checkout accepts invalid name and postal code | standard_user | Medium |
| 2 | Checkout can be started with an empty cart | standard_user | High |
| 3 | Price sorting does not work | problem_user | Medium |
| 4 | All products show the same "not found" image | problem_user | High |

## Usability observation
Only one of each product can be added to the cart.

## How to run
```
pip install pytest-playwright
playwright install chromium
pytest -v
```

## Files
- `test_shop.py`: login and checkout tests
- `test_advanced.py`: data-driven, sorting, image and total tests
