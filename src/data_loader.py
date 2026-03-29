import json
from logger import logger

def load_json(file_name):
    try:
        with open(file_name, "r", encoding="utf-8") as file:
            data = json.load(file)
            logger.info(f"{len(data)} Kunden aus JSON geladen")
            return data
    except FileNotFoundError:
        logger.error(f"Datei nicht gefunden: {file_name}")
        return None
    except json.JSONDecodeError:
        logger.error("JSON Datei ist ungültig")
        return None