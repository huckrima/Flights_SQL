# Flights SQL

Python-Lernprojekt für parametrisierte Abfragen eines lokalen SQLite-Flugdatensatzes.

## Start und Tests

```bash
python3 main.py
python3 -m unittest test_flights_data
```

Die Datenbank wird unter `data/flights.sqlite3` schreibgeschützt geöffnet; abhängig von ihrem Schema sind Abfragen nach Flug-ID, Datum, Airline und Startflughafen vorgesehen. Die Tests verwenden eine kleine synthetische SQLite-Datenbank. Das reale, große Datenbankfile wurde beim Wartungstest nicht ausgeführt; das Datumsschema (`DAY`, `MONTH`, `YEAR`) muss gegebenenfalls daran abgeglichen werden. Keine Live-Flugdaten.
