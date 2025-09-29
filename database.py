import sqlite3
import os

DB_FILE = "reservations.db"

def initialize_db():
    # Remove old DB if exists to ensure correct columns
    if os.path.exists(DB_FILE):
        os.remove(DB_FILE)

    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE reservations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            flight_number TEXT NOT NULL,
            departure TEXT NOT NULL,
            destination TEXT NOT NULL,
            date TEXT NOT NULL,
            seat_number TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def add_reservation(data):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO reservations (name, flight_number, departure, destination, date, seat_number)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (data["name"], data["flight_number"], data["departure"],
          data["destination"], data["date"], data["seat_number"]))
    conn.commit()
    conn.close()

def get_reservations():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM reservations')
    rows = cursor.fetchall()
    conn.close()
    reservations = []
    for row in rows:
        reservations.append({
            "id": row[0],
            "name": row[1],
            "flight_number": row[2],
            "departure": row[3],
            "destination": row[4],
            "date": row[5],
            "seat_number": row[6]
        })
    return reservations

def delete_reservation(res_id):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('DELETE FROM reservations WHERE id=?', (res_id,))
    conn.commit()
    conn.close()
