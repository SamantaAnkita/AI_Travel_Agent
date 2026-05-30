from langchain.tools import tool
from utils.db import connect_db


# =========================
# Internal Helper Functions
# =========================

def _search_places(city: str):

    conn = connect_db()

    cursor = conn.cursor()

    query = """
    SELECT * FROM places
    WHERE LOWER(city) = LOWER(?)
    """

    cursor.execute(query, (city,))

    places = cursor.fetchall()

    conn.close()

    if not places:
        return f"No tourist places found in {city}."

    results = []

    for place in places:

        results.append(
            f"Place: {place['place_name']} | "
            f"Type: {place['type']} | "
            f"Rating: {place['rating']}"
        )

    return "\n".join(results)


def _search_places_by_type(
    city: str,
    place_type: str
):

    conn = connect_db()

    cursor = conn.cursor()

    query = """
    SELECT * FROM places
    WHERE LOWER(city) = LOWER(?)
    AND LOWER(type) = LOWER(?)
    """

    cursor.execute(
        query,
        (city, place_type)
    )

    places = cursor.fetchall()

    conn.close()

    if not places:
        return f"No {place_type} places found in {city}."

    results = []

    for place in places:

        results.append(
            f"Place: {place['place_name']} | "
            f"Type: {place['type']} | "
            f"Rating: {place['rating']}"
        )

    return "\n".join(results)


def _search_best_places(city: str):

    conn = connect_db()

    cursor = conn.cursor()

    query = """
    SELECT * FROM places
    WHERE LOWER(city) = LOWER(?)
    ORDER BY rating DESC
    LIMIT 5
    """

    cursor.execute(query, (city,))

    places = cursor.fetchall()

    conn.close()

    if not places:
        return f"No tourist places found in {city}."

    results = []

    for place in places:

        results.append(
            f"Place: {place['place_name']} | "
            f"Type: {place['type']} | "
            f"Rating: {place['rating']}"
        )

    return "\n".join(results)


# =========================
# LangChain Tool Wrappers
# =========================

@tool
def search_places(city: str):

    """
    Search tourist places in a city.
    """

    return _search_places(city)


@tool
def search_places_by_type(
    city: str,
    place_type: str
):

    """
    Search places in a city by type.
    """

    return _search_places_by_type(
        city,
        place_type
    )


@tool
def search_best_places(city: str):

    """
    Search top-rated tourist places in a city.
    """

    return _search_best_places(city)


# =========================
# Test Functions
# =========================

if __name__ == "__main__":

    city = "Goa"

    print(f"\nPlaces in {city}:\n")
    print(_search_places(city))

    print(f"\nBeaches in {city}:\n")
    print(_search_places_by_type(city, "Beach"))

    print(f"\nBest Places in {city}:\n")
    print(_search_best_places(city))