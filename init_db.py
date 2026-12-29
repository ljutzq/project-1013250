import sqlite3


def initialize_database():
    connection = sqlite3.connect("cinema.db")
    connection.execute("PRAGMA foreign_keys = ON")

    with open("schema.sql", encoding="utf-8") as file:
        connection.executescript(file.read())

    movie_count = connection.execute(
        "SELECT COUNT(*) FROM movies"
    ).fetchone()[0]

    if movie_count == 0:
        movies = [
            ("How High", "Comedy", 93, "howhigh.jpg"),
            ("Kad Porastem Biću Kengur", "Comedy", 92, "kengur.jpg"),
            ("Spider-Man: Brand New Day", "Action", 145, "spiderman.jpg"),
            ("Šišanje", "Crime/Drama", 102, "sisanje.jpg"),
            ("Dune: Part Three", "Sci-Fi", 150, "dune.jpg"),
            ("Avengers: Endgame", "Action", 181, "endgame.jpg")
        ]

        connection.executemany(
            "INSERT INTO movies (title, genre, duration, poster) VALUES (?, ?, ?, ?)",
            movies
        )

    show_count = connection.execute(
        "SELECT COUNT(*) FROM shows"
    ).fetchone()[0]

    if show_count == 0:
        times = ["15:00", "18:00", "21:00"]

        for movie_id in range(1, 7):
            for time in times:
                connection.execute(
                    "INSERT INTO shows (movie_id, show_date, show_time) VALUES (?, ?, ?)",
                    (movie_id, "2027-01-02", time)
                )

    seat_count = connection.execute(
        "SELECT COUNT(*) FROM seats"
    ).fetchone()[0]

    if seat_count == 0:
        rows = ["A", "B", "C", "D", "E"]

        for row in rows:
            for number in range(1, 9):
                connection.execute(
                    "INSERT INTO seats (row_letter, seat_number) VALUES (?, ?)",
                    (row, number)
                )

    connection.commit()
    connection.close()