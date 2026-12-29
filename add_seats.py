import sqlite3

connection = sqlite3.connect("cinema.db")

rows = ["A", "B", "C", "D", "E"]

for row in rows:
    for number in range(1, 9):
        connection.execute(
            "INSERT INTO seats (row_letter, seat_number) VALUES (?, ?)",
            (row, number)
        )

connection.commit()
connection.close()