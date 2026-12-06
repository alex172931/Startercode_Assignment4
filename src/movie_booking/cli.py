"""Command line entry point for the movie booking package."""
import argparse

from movie_booking import __version__
from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie


def run_demo():
    """Run a short demo that shows every business rule."""
    system = BookingSystem()
    movie = Movie("The Batman", 5)
    print(f"Movie Ticket Booking System v{__version__}")
    print(f"Movie: {movie.title} - {movie.available_seats} seats available\n")

    attempts = [
        (Customer("John", 25), 2),   # valid booking
        (Customer("Tim", 10), 1),    # too young
        (Customer("Sara", 30), 0),   # invalid quantity
        (Customer("Mike", 40), 10),  # not enough seats
        (Customer("Emma", 19), 3),   # books the last seats
        (Customer("Liam", 22), 1),   # movie is sold out
    ]
    for customer, tickets in attempts:
        result = system.book_ticket(customer, movie, tickets)
        status = "OK  " if result["success"] else "FAIL"
        print(f"[{status}] {customer.name} (age {customer.age}) books {tickets} "
              f"ticket(s): {result['message']} -> seats left: {movie.available_seats}")


def main(argv=None):
    parser = argparse.ArgumentParser(prog="movie-booking",
                                     description="Book tickets for a movie.")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("--title", default="The Batman", help="movie title")
    parser.add_argument("--seats", type=int, help="available seats for the movie")
    parser.add_argument("--name", default="Customer", help="customer name")
    parser.add_argument("--age", type=int, help="customer age")
    parser.add_argument("--tickets", type=int, help="number of tickets to book")
    args = parser.parse_args(argv)

    if args.seats is None or args.age is None or args.tickets is None:
        run_demo()
        return 0

    movie = Movie(args.title, args.seats)
    result = BookingSystem().book_ticket(Customer(args.name, args.age), movie, args.tickets)
    print(result["message"])
    print(f"Seats left for {movie.title}: {movie.available_seats}")
    return 0 if result["success"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
