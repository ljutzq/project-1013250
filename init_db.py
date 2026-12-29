import sqlite3

connection = sqlite3.connect("cinema.db")

with open("schema.sql") as file:
    connection.executescript(file.read())

connection.commit()
connection.close()