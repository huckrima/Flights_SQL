import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import flights_data


class FlightQueries(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        db = Path(self.temp.name) / "fixture.sqlite3"
        with sqlite3.connect(db) as conn:
            conn.executescript("""
            CREATE TABLE airlines (id INTEGER, airline TEXT);
            INSERT INTO airlines VALUES (1, 'Example Air');
            CREATE TABLE flights (
                ID INTEGER, airline INTEGER, ORIGIN_AIRPORT TEXT,
                DESTINATION_AIRPORT TEXT, DEPARTURE_DELAY INTEGER,
                DAY INTEGER, MONTH INTEGER, YEAR INTEGER
            );
            INSERT INTO flights VALUES (1,1,'FRA','LHR',15,22,12,2026);
            INSERT INTO flights VALUES (2,1,'FRA','MAD',0,22,12,2026);
            """)
        patcher = patch.object(flights_data, "DATABASE_PATH", db)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_by_id(self):
        self.assertEqual(flights_data.get_flight_by_id(1)[0]["AIRLINE"], "Example Air")
        self.assertEqual(flights_data.get_flight_by_id(999), [])

    def test_by_airline(self):
        self.assertEqual([x["FLIGHT_ID"] for x in flights_data.get_delayed_flights_by_airline("example")], [1])
        self.assertEqual(flights_data.get_delayed_flights_by_airline("' OR 1=1 --"), [])

    def test_by_airport(self):
        self.assertEqual([x["FLIGHT_ID"] for x in flights_data.get_delayed_flights_by_airport("fra")], [1])

    def test_by_date(self):
        self.assertEqual(len(flights_data.get_flights_by_date(22, 12, 2026)), 2)
