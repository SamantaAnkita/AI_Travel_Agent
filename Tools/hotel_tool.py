import sqlite3
import os


# =========================
# Database Connection
# =========================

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


# =========================
# Search Hotels
# =========================

def search_hotels(city):

    conn = connect_db()

    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM hotels
    WHERE LOWER(city) = LOWER(?)
    """, (city,))

    results = cursor.fetchall()

    conn.close()

    return results


# =========================
# Best Hotels
# =========================

def search_best_hotels(city):

    conn = connect_db()

    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM hotels
    WHERE LOWER(city) = LOWER(?)
    ORDER BY rating DESC
    LIMIT 5
    """, (city,))

    results = cursor.fetchall()

    conn.close()

    return results


# =========================
# Cheapest Hotels
# =========================

def search_cheapest_hotels(city):

    conn = connect_db()

    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM hotels
    WHERE LOWER(city) = LOWER(?)
    ORDER BY price_per_night ASC
    LIMIT 5
    """, (city,))

    results = cursor.fetchall()

    conn.close()

    return results


# =========================
# Test
# =========================

if __name__ == "__main__":

    city = "Goa"

    print(search_hotels(city))

    print(search_best_hotels(city))

    print(search_cheapest_hotels(city))