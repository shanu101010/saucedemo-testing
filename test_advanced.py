import pytest
from playwright.sync_api import Page, expect
from test_shop import login, open_checkout, fill_details

USERS = ["standard_user", "problem_user"]

def login_as(page: Page, user):
    page.goto("https://www.saucedemo.com")
    page.get_by_placeholder("Username").fill(user)
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.locator('[data-test="login-button"]').click()
    expect(page.locator(".inventory_item").first).to_be_visible()

@pytest.mark.parametrize("user", USERS)
def test_price_sorting(page: Page, user):
    login_as(page, user)
    page.locator('[data-test="product-sort-container"]').select_option("lohi")
    texts = page.locator(".inventory_item_price").all_inner_texts()
    prices = [float(t.replace("$", "")) for t in texts]
    assert prices == sorted(prices)

@pytest.mark.parametrize("user", USERS)
def test_product_images_are_different(page: Page, user):
    login_as(page, user)
    images = page.locator(".inventory_item img")
    sources = [images.nth(i).get_attribute("src") for i in range(images.count())]
    assert len(set(sources)) == len(sources)

@pytest.mark.parametrize("first,last,code", [
    ("", "User", "500001"),
    ("Test", "", "500001"),
    ("Test", "User", ""),
])
def test_required_fields(page: Page, first, last, code):
    open_checkout(page)
    fill_details(page, first, last, code)
    expect(page.locator('[data-test="error"]')).to_be_visible()

def test_item_total(page: Page):
    login(page)
    page.locator('[data-test="add-to-cart-sauce-labs-backpack"]').click()
    page.locator('[data-test="add-to-cart-sauce-labs-bike-light"]').click()
    page.locator('[data-test="shopping-cart-link"]').click()
    page.locator('[data-test="checkout"]').click()
    fill_details(page, "Test", "User", "500001")
    expect(page.locator('[data-test="subtotal-label"]')).to_contain_text("39.98")
