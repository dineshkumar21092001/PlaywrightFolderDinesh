Feature: Order Transaction
  Tests related to Order Transactions

  Scenario Outline: Verify order success message shown in details page
    Given Place the order with <email> and <password>
    And User is on the landing page
    When login to portal with <email> and <password>
    And navigate to Orderpage
    And select the orderId
    Then order message is successfully displayed

  Examples:
    |  email                  |  password   |
    |  dinesh200109@gmail.com |  1234567890 |
