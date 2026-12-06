# Acceptance Scenarios

The automated version is in `features/movie_booking.feature` and runs with pytest-bdd.

```gherkin
Feature: Movie ticket booking
  As a customer
  I want to book tickets for a movie
  So that I can watch it at the cinema

  # Success scenarios

  Scenario: Successful booking reduces available seats
    Given a movie has 20 available seats
    And a customer is 25 years old
    When the customer books 2 tickets
    Then the booking is successful
    And 18 seats remain available

  Scenario: A 13 year old customer books the last seats
    Given a movie has 4 available seats
    And a customer is 13 years old
    When the customer books 4 tickets
    Then the booking is successful
    And 0 seats remain available

  # Failure scenarios

  Scenario: Underage customer cannot book tickets
    Given a movie has 20 available seats
    And a customer is 12 years old
    When the customer books 1 tickets
    Then the booking is rejected with the message "Customer does not meet age requirement"
    And 20 seats remain available

  Scenario Outline: Ticket quantity must be greater than zero
    Given a movie has 20 available seats
    And a customer is 30 years old
    When the customer books <tickets> tickets
    Then the booking is rejected with the message "Invalid ticket quantity"
    And 20 seats remain available

    Examples:
      | tickets |
      | 0       |
      | -3      |

  Scenario: Customer cannot book more tickets than available seats
    Given a movie has 3 available seats
    And a customer is 40 years old
    When the customer books 5 tickets
    Then the booking is rejected with the message "Not enough seats available"
    And 3 seats remain available

  Scenario: Sold out movie does not accept more bookings
    Given a movie with 10 seats is sold out
    And a customer is 22 years old
    When the customer books 1 tickets
    Then the booking is rejected with the message "Movie sold out"
    And 0 seats remain available
```
