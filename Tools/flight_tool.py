import sqlite3
import os


def connect_db():

    BASE_DIR = os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )

    db_path = os.path.join(
        BASE_DIR,
        "database",
        "travel.db"
    )

    conn = sqlite3.connect(db_path)

    return conn


def search_flights(source, destination):

    conn = connect_db()

    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM flights
    WHERE LOWER(source) = LOWER(?)
    AND LOWER(destination) = LOWER(?)
    """, (source, destination))

    results = cursor.fetchall()

    conn.close()

    return results