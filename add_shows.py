import sqlite3

connection = sqlite3.connect("cinema.db")
connection.execute("PRAGMA foreign_keys = ON")

times = ["15:00", "18:00", "21:00"]

for movie_id in range(1, 7):
    for time in times:
        connection.execute(
            "INSERT INTO shows (movie_id, show_date, show_time) VALUES (?, ?, ?)",
            (movie_id, "2027-01-02", time)
        )

connection.commit()
connection.close()