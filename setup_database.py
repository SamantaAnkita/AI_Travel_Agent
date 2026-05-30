import sqlite3
import json


# =========================
# Connect Database
# =========================

conn = sqlite3.connect("Database/travel.db")

cursor = conn.cursor()

print("Database created successfully")


# =========================
# Delete Old Tables
# =========================

cursor.execute("DROP TABLE IF EXISTS flights")

cursor.execute("DROP TABLE IF EXISTS hotels")

cursor.execute("DROP TABLE IF EXISTS places")


# =========================
# Create Flights Table
# =========================

cursor.execute("""
CREATE TABLE flights (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    flight_id TEXT,
    airline TEXT,
    source TEXT,
    destination TEXT,
    departure_time TEXT,
    arrival_time TEXT,
    price REAL
)
""")


# =========================
# Load Flights JSON
# =========================

with open("data/flights.json", "r") as file:

    flights = json.load(file)


# =========================
# Insert Flights Data
# =========================

for flight in flights:

    cursor.execute("""
    INSERT INTO flights (
        flight_id,
        airline,
        source,
        destination,
        departure_time,
        arrival_time,
        price
    )
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        flight["flight_id"],
        flight["airline"],
        flight["from"],
        flight["to"],
        flight["departure_time"],
        flight["arrival_time"],
        flight["price"]
    ))


print("Flights data inserted successfully")


# =========================
# Create Hotels Table
# =========================

cursor.execute("""
CREATE TABLE hotels (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    hotel_name TEXT,
    city TEXT,
    price_per_night INTEGER,
    rating REAL
)
""")


# =========================
# Load Hotels JSON
# =========================

with open("data/hotels.json", "r") as file:

    hotels = json.load(file)


# =========================
# Insert Hotels Data
# =========================

for hotel in hotels:

    cursor.execute("""
    INSERT INTO hotels (
        hotel_name,
        city,
        price_per_night,
        rating
    )
    VALUES (?, ?, ?, ?)
    """, (
        hotel["name"],
        hotel["city"],
        hotel["price_per_night"],
        hotel["stars"]
    ))


print("Hotels data inserted successfully")


# =========================
# Create Places Table
# =========================

cursor.execute("""
CREATE TABLE places (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    place_name TEXT,
    city TEXT,
    type TEXT,
    rating REAL
)
""")


# =========================
# Load Places JSON
# =========================

with open("data/places.json", "r") as file:

    places = json.load(file)


# =========================
# Insert Places Data
# =========================

for place in places:

    cursor.execute("""
    INSERT INTO places (
        place_name,
        city,
        type,
        rating
    )
    VALUES (?, ?, ?, ?)
    """, (
        place["name"],
        place["city"],
        place["type"],
        place["rating"]
    ))


print("Places data inserted successfully")


# =========================
# Save Changes
# =========================

conn.commit()

conn.close()

print("Database setup completed successfully")