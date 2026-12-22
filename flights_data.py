"""Read-only, parameterized SQLite queries for the local flight dataset."""
from pathlib import Path
import sqlite3

DATABASE_PATH = Path(__file__).resolve().parent / "data" / "flights.sqlite3"
BASE_QUERY = """
SELECT flights.ID AS FLIGHT_ID, flights.ORIGIN_AIRPORT,
       flights.DESTINATION_AIRPORT, airlines.airline AS AIRLINE,
       flights.DEPARTURE_DELAY AS DELAY
FROM flights JOIN airlines ON flights.airline = airlines.id
"""


def execute_query(query, params):
    """Return materialized dictionaries before closing the connection."""
    try:
        # Never create an empty database when the dataset is missing.
        with sqlite3.connect(Path(DATABASE_PATH).resolve().as_uri() + "?mode=ro", uri=True) as conn:
            conn.row_factory = sqlite3.Row
            return [dict(row) for row in conn.execute(query, params)]
    except sqlite3.Error as exc:
        print("Query error:", exc)
        return []


def get_flight_by_id(flight_id):
    return execute_query(BASE_QUERY + " WHERE flights.ID = :id", {"id": flight_id})


def get_delayed_flights_by_airline(airline):
    return execute_query(
        BASE_QUERY + " WHERE LOWER(airlines.airline) LIKE LOWER(:name) AND flights.DEPARTURE_DELAY > 0",
        {"name": "%" + airline + "%"},
    )


def get_delayed_flights_by_airport(airport):
    return execute_query(
        BASE_QUERY + " WHERE UPPER(flights.ORIGIN_AIRPORT) = UPPER(:airport) AND flights.DEPARTURE_DELAY > 0",
        {"airport": airport},
    )


def get_flights_by_date(day, month, year):
    return execute_query(
        BASE_QUERY + " WHERE flights.DAY = :day AND flights.MONTH = :month AND flights.YEAR = :year",
        {"day": day, "month": month, "year": year},
    )
