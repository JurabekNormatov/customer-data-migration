import os
import sys

# Damit Python die anderen Dateien findet
sys.path.append(os.path.dirname(__file__))

from db_connection import connect_db
from data_loader import load_json
from data_importer import insert_data
from logger import logger

def main():
    try:
        # Datenbankverbindung aufbauen
        connection = connect_db()
        if not connection:
            logger.error("Kein Verbindung zur Datenbank!")
            return

        # JSON Datei laden
        data = load_json("sample_data/sample_customers.json")
        if not data:
            logger.error("Keine Daten gefunden!")
            return

        # Daten importieren
        insert_data(data, connection)

    except Exception as e:
        logger.error(f"Fehler: {e}")
    finally:
        if connection and connection.is_connected():
            connection.close()
            logger.info("Datenbankverbindung geschlossen.")

if __name__ == "__main__":
    main()