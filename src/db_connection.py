import mysql.connector
import os
from dotenv import load_dotenv
from logger import logger

load_dotenv()

def connect_db():
    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )
        logger.info("Datenbankverbindung erfolgreich!")
        return connection
    except mysql.connector.Error as e:
        logger.error(f"Verbindungsfehler: {e}")
        return None