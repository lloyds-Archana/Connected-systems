from behave import when, then
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage
from utility.retry import retry_test


@when( "I login to SauceDemo")
def step_impl(context):
    login_page = LoginPage(context.page)
    login_page.load()
    login_page.login("standard_user", "secret_sauce")


@when("I add product to cart")
def step_impl(context):
    inventory = InventoryPage(context.page)
    inventory.add_first_item_to_cart()
    inventory.go_to_cart()


@when("I checkout using API data")
def step_impl(context):
    checkout = CheckoutPage(context.page)
    checkout.start_checkout()

    
    checkout.fill_details(
        first_name=context.pet_name,
        last_name="Automation",
        postal_code=str(context.pet_id)
    )

    checkout.finish_checkout()


@then("I should see order success")
def step_impl(context):
    checkout = CheckoutPage(context.page)
    assert checkout.is_success()

@when("I login to SauceDemo with invalid credentials")
def step_impl(context):
    login_page = LoginPage(context.page)
    login_page.load()
    login_page.login("wrong_user", "secret_wrong")


@then("I should see an error message")
def step_error(context):
    error = context.page.locator("[data-test='error']")
    assert error.is_visible()
