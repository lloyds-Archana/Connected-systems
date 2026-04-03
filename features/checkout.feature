
Feature: Connected Systems Journey

  @positive
  Scenario: API driven UI checkout
    Given I create a pet using API
    When I login to SauceDemo
    And I add product to cart
    And I checkout using API data
    Then I should see order success

  # Scenario: API driven UI checkout with retry
  #   Given I create a pet using API
  #   When I login to SauceDemo
  #   And I add product to cart
  #   And I checkout using API data
  #   Then I should see order success

  @negative
  Scenario: Invalid login
    Given I create a pet using API
    When I login to SauceDemo with invalid credentials
    Then I should see an error message