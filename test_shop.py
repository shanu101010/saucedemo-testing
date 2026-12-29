from playwright.sync_api import Page, expect

URL = "https://www.saucedemo.com"

def login(page: Page, password="secret_sauce"):
    page.goto(URL)
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill(password)
    page.locator('[data-test="login-button"]').click()

def open_checkout(page: Page, add_item=True):
    login(page)
    if add_item:
        page.locator('[data-test="add-to-cart-sauce-labs-backpack"]').click()
    page.locator('[data-test="shopping-cart-link"]').click()
    page.locator('[data-test="checkout"]').click()

def fill_details(page: Page, first, last, code):
    page.locator('[data-test="firstName"]').fill(first)
    page.locator('[data-test="lastName"]').fill(last)
    page.locator('[data-test="postalCode"]').fill(code)
    page.locator('[data-test="continue"]').click()

def test_wrong_password(page: Page):
    login(page, password="wrong")
    expect(page.locator('[data-test="error"]')).to_be_visible()

def test_checkout_without_name(page: Page):
    open_checkout(page)
    fill_details(page, "", "", "500001")
    expect(page.locator('[data-test="error"]')).to_be_visible()

def test_checkout_random_characters(page: Page):
    open_checkout(page)
    fill_details(page, "@@@", "###", "abc")
    expect(page.locator('[data-test="error"]')).to_be_visible()

def test_checkout_empty_cart(page: Page):
    open_checkout(page, add_item=False)
    expect(page).to_have_url(f"{URL}/cart.html")

def test_successful_order(page: Page):
    open_checkout(page)
    fill_details(page, "Test", "User", "500001")
    page.locator('[data-test="finish"]').click()
    expect(page).to_have_url(f"{URL}/checkout-complete.html")
