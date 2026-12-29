import sqlite3

connection = sqlite3.connect("cinema.db")

result = connection.execute("""
    SELECT movies.title, shows.show_date, shows.show_time
    FROM shows
    JOIN movies ON shows.movie_id = movies.id
    WHERE shows.id = ?
""", (4,))

print(result.fetchall())

connection.close()