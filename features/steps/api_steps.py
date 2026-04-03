from behave import given
from utility.api_client import create_pet
from utility.retry import retry_test


@given("I create a pet using API")
@retry_test()
def step_impl(context):
    pet = create_pet()
    context.pet_name = pet['name']
    context.pet_id = pet['id']
