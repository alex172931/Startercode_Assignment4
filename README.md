# Movie Ticket Booking System

CSCN73010 Software Quality III: Build and Release, Assignment 4.

A small Python app that books movie tickets. It is packaged with `pyproject.toml`
and tested with unit tests and Given/When/Then acceptance tests (pytest-bdd).

## Business rules

1. Customers must be at least 13 years old to book tickets.
2. Ticket quantity must be greater than zero.
3. Customers cannot book more tickets than available seats.
4. Successful bookings reduce the available seat count.
5. Sold-out movies cannot accept additional bookings.

## Project structure

```
pyproject.toml                  packaging configuration
src/movie_booking/              the application package
    movie.py, customer.py, booking_system.py
    cli.py                      command line entry point (movie-booking)
    __main__.py                 allows "python -m movie_booking"
drivers/booking_driver.py       Application Driver Layer
tests/unit/                     unit tests
tests/acceptance/features/      Gherkin scenarios (.feature)
tests/acceptance/test_movie_booking.py   step definitions
```

## Packaging commands (Ubuntu)

```bash
# 1. Build tools
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip build

# 2. Build the source distribution and the wheel
python -m build
ls -l dist/
# dist/movie_booking_system-1.0.0.tar.gz
# dist/movie_booking_system-1.0.0-py3-none-any.whl
deactivate

# 3. Install in a clean virtual environment
python3 -m venv clean-env
source clean-env/bin/activate
pip list                                   # only pip is installed
pip install dist/movie_booking_system-1.0.0-py3-none-any.whl
pip show movie-booking-system

# 4. Run the installed app
cd /tmp                                    # leave the project folder
movie-booking                              # demo of all business rules
movie-booking --seats 20 --age 25 --tickets 2
movie-booking --version
python -m movie_booking --seats 3 --age 40 --tickets 5
deactivate
```

The sdist can be installed the same way:
`pip install dist/movie_booking_system-1.0.0.tar.gz`

On Windows, replace `source clean-env/bin/activate` with `clean-env\Scripts\activate`.

## Running the tests

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[test]"
pytest -v                       # unit + acceptance tests
pytest tests/acceptance -v      # acceptance tests only
```
