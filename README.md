# Customer Data Migration

Mein IHK-Abschlussprojekt (82/100 Punkte).

Eine ETL-Pipeline in Python, die Kundendaten aus einer JSON-Datei liest
und in eine MySQL-Datenbank importiert.

## Was es macht

- JSON-Datei laden und einlesen
- Daten in 4 Tabellen speichern: `kunde`, `alias`, `blocks`, `excludes`
- Logging für jeden Schritt
- Fehlerbehandlung mit Rollback falls etwas schiefläuft
- Datenbankverbindung über `.env` (kein Passwort im Code)

## Voraussetzungen

- Python 3.10+
- MySQL läuft lokal

## Installation
```bash
git clone https://github.com/JurabekNormatov/customer-data-migration.git
cd customer-data-migration
pip install -r requirements.txt
cp .env.example .env
# .env öffnen und eigene Zugangsdaten eintragen
mysql -u root -p < database/schema.sql
python3 src/main.py
```

## Datenbankstruktur
```sql
kunde    — id, kname, projectNr, unit, unitSize, price, exAmount
alias    — id, kunden_id, alias
blocks   — id, kunden_id, regex
excludes — id, kunden_id, excl
```

## Technologien

Python, MySQL, mysql-connector-python, python-dotenv

