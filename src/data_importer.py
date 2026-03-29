from logger import logger

def insert_data(data, connection):
    cursor = connection.cursor()

    for kunde in data:
        try:
            # Kunde einfügen
            cursor.execute("""
                INSERT INTO kunde (kname, projectNr, unit, unitSize, price, exAmount)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (
                kunde.get("name"),
                kunde.get("projectNr"),
                kunde.get("unit"),
                kunde.get("unitSize"),
                kunde.get("price"),
                kunde.get("exAmount")
            ))

            kunde_id = cursor.lastrowid
            logger.info(f"Kunde eingefügt: {kunde.get('name')}")

            # Aliase einfügen
            for alias in kunde.get("aliases", []):
                cursor.execute("""
                    INSERT INTO alias (kunden_id, alias)
                    VALUES (%s, %s)
                """, (kunde_id, alias))

            # Blocks einfügen
            for blocks in kunde.get("blocks", []):
                for regex in blocks:
                    cursor.execute("""
                        INSERT INTO blocks (kunden_id, regex)
                        VALUES (%s, %s)
                    """, (kunde_id, regex))

            # Excludes einfügen
            for excl in kunde.get("excludes", []):
                cursor.execute("""
                    INSERT INTO excludes (kunden_id, excl)
                    VALUES (%s, %s)
                """, (kunde_id, excl))

            connection.commit()

        except Exception as e:
            logger.error(f"Fehler bei Kunde {kunde.get('name')}: {e}")
            connection.rollback()
            continue

    cursor.close()
    logger.info("Import abgeschlossen!")