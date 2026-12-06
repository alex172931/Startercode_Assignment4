"""Application Driver Layer.

The acceptance tests talk only to this class. They use business words
(a movie with seats, a customer with an age, book tickets). The driver
knows how the application works (Movie, Customer, BookingSystem and the
result dictionary). If the implementation changes, only this file has
to change, not the scenarios.
"""
from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie


class BookingDriver:
    def __init__(self):
        self.system = BookingSystem()
        self.movie = None
        self.customer = None
        self.result = None

    # --- Given -------------------------------------------------------
    def create_movie(self, title, seats):
        self.movie = Movie(title, seats)

    def create_sold_out_movie(self, title, seats):
        """Create a movie and sell every seat to another customer."""
        self.create_movie(title, seats)
        other = Customer("Other customer", 30)
        self.system.book_ticket(other, self.movie, seats)

    def create_customer(self, name, age):
        self.customer = Customer(name, age)

    # --- When --------------------------------------------------------
    def book_tickets(self, count):
        self.result = self.system.book_ticket(self.customer, self.movie, count)
        return self.result

    # --- Then --------------------------------------------------------
    def booking_was_successful(self):
        return self.result is not None and self.result["success"]

    def rejection_reason(self):
        return self.result["message"]

    def seats_remaining(self):
        return self.movie.available_seats
