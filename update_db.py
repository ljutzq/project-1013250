import sqlite3

connection = sqlite3.connect("cinema.db")

connection.execute(
    "ALTER TABLE bookings ADD COLUMN booking_reference TEXT"
)

connection.commit()
connection.close()