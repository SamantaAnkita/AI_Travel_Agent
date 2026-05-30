import sqlite3

# from utils.constants import DATABASE_PATH


def connect_db():

    conn = sqlite3.connect("database/travel.db")
    conn.row_factory = sqlite3.Row

    return conn