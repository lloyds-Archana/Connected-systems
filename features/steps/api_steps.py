import os
from behave import given
from utility.api_client import create_pet
from utility.retry import retry_test


@given("I create a pet using API")
@retry_test()
def step_impl(context):
    url=os.getenv("BASE_URL_API")
    pet = create_pet(url)
    context.pet_name = pet['name']
    context.pet_id = pet['id']
