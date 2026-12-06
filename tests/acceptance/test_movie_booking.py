"""Step definitions for the movie booking acceptance tests.

Each step only calls the BookingDriver. No step creates Movie,
Customer or BookingSystem objects directly.
"""
import pytest
from pytest_bdd import given, parsers, scenarios, then, when

from drivers.booking_driver import BookingDriver

scenarios("movie_booking.feature")


@pytest.fixture
def driver():
    return BookingDriver()


@given(parsers.parse("a movie has {seats:d} available seats"))
def movie_with_seats(driver, seats):
    driver.create_movie("The Batman", seats)


@given(parsers.parse("a movie with {seats:d} seats is sold out"))
def sold_out_movie(driver, seats):
    driver.create_sold_out_movie("The Batman", seats)


@given(parsers.parse("a customer is {age:d} years old"))
def customer_with_age(driver, age):
    driver.create_customer("Test customer", age)


@when(parsers.parse("the customer books {tickets:d} tickets"))
def customer_books(driver, tickets):
    driver.book_tickets(tickets)


@then("the booking is successful")
def booking_successful(driver):
    assert driver.booking_was_successful()


@then(parsers.parse('the booking is rejected with the message "{message}"'))
def booking_rejected(driver, message):
    assert not driver.booking_was_successful()
    assert driver.rejection_reason() == message


@then(parsers.parse("{seats:d} seats remain available"))
def seats_remaining(driver, seats):
    assert driver.seats_remaining() == seats
