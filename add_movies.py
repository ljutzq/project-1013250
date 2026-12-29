import sqlite3

connection = sqlite3.connect("cinema.db")

movies = [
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

connection.commit()
connection.close()