import sqlite3
from flask import Flask, render_template, request 
from helpers import linear_search, generate_reference, valid_name
from init_db import initialize_database

app = Flask(__name__)
initialize_database()

@app.route("/")
def index():
    connection = sqlite3.connect("cinema.db")
    connection.row_factory = sqlite3.Row

    # show 3 random movies on the homepage
    movies = connection.execute(
        "SELECT * FROM movies ORDER BY RANDOM() LIMIT 3"
    ).fetchall()

    connection.close()

    return render_template("index.html", movies=movies)


@app.route("/bookings", methods=["GET", "POST"])
def bookings():

    if request.method == "POST":

        reference = request.form.get("reference", "").strip().upper()

        connection = sqlite3.connect("cinema.db")
        connection.row_factory = sqlite3.Row

        # get booking details using the booking reference
        results = connection.execute("""
            SELECT bookings.customer_name, movies.title,
                   shows.show_date, shows.show_time,
                   seats.row_letter, seats.seat_number
            FROM bookings
            JOIN shows ON bookings.show_id = shows.id
            JOIN movies ON shows.movie_id = movies.id
            JOIN seats ON bookings.seat_id = seats.id
            WHERE bookings.booking_reference = ?
        """, (reference,)).fetchall()

        connection.close()

        return render_template("bookings.html", results=results,
                               reference=reference)

    return render_template("bookings.html")

@app.route("/movies")
def movies():
    connection = sqlite3.connect("cinema.db")
    connection.row_factory = sqlite3.Row

    movies = connection.execute("SELECT * FROM movies").fetchall()

    connection.close()

    query = request.args.get("search", "").strip()

    # search movies if the user entered something
    if query:
        movies = linear_search(movies, query)

    return render_template("movies.html", movies=movies)

@app.route("/book/<int:movie_id>")
def book(movie_id):
    connection = sqlite3.connect("cinema.db")
    connection.row_factory = sqlite3.Row

    movie = connection.execute(
        "SELECT * FROM movies WHERE id = ?",
        (movie_id,)
    ).fetchone()

    if movie is None:
        connection.close()
        return render_template("message.html",
                    message="Movie not found.",
                    status="error"), 404

    # get the showtimes for the movie
    shows = connection.execute(
        "SELECT * FROM shows WHERE movie_id = ? ORDER BY show_time",
        (movie_id,)
    ).fetchall()

    connection.close()

    return render_template("book.html", movie=movie, shows=shows)

@app.route("/seats/<int:show_id>")
def seats(show_id):
    connection = sqlite3.connect("cinema.db")
    connection.row_factory = sqlite3.Row

    show = connection.execute(
        "SELECT id FROM shows WHERE id = ?",
        (show_id,)
    ).fetchone()

    if show is None:
        connection.close()
        return render_template("message.html",
                               message="Screening not found.",
                               status="error"), 404

    seats = connection.execute(
        "SELECT * FROM seats ORDER BY row_letter, seat_number"
    ).fetchall()

    # find seats already booked for that screening
    booked = connection.execute(
        "SELECT seat_id FROM bookings WHERE show_id = ?",
        (show_id,)
    ).fetchall()

    booked_seats = []

    # count how many seats are booked
    booked_count = connection.execute(
        "SELECT COUNT(*) FROM bookings WHERE show_id = ?",
        (show_id,)
    ).fetchone()[0]

    available_seats = len(seats) - booked_count

    for booking in booked:
        booked_seats.append(booking["seat_id"])
    connection.close()

    return render_template("seats.html",
                           seats=seats,
                           show_id=show_id,
                           booked_seats=booked_seats,
                           available_seats=available_seats)

@app.route("/confirm", methods=["POST"])
def confirm():
    customer_name = request.form.get("customer_name", "").strip()
    show_id = request.form.get("show_id", type=int)
    seat_ids = request.form.get("seat_ids", "")
    # use one reference for all selected seats
    booking_reference = generate_reference()

    if not valid_name(customer_name):
        return render_template("message.html",
                       message="Please enter a valid name.",
                       status="error")

    if not seat_ids:
        return render_template("message.html",
                       message="Please select at least one seat.",
                       status="error")

    if not show_id:
        return render_template("message.html",
                       message="Invalid screening.",
                       status="error")

    # convert seat IDs into a list
    seat_ids = seat_ids.split(",")

    connection = sqlite3.connect("cinema.db")
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")

    try:
        # save each selected seat separately
        for seat_id in seat_ids:
            connection.execute(
                "INSERT INTO bookings (customer_name, show_id, seat_id, booking_reference) VALUES (?, ?, ?, ?)",
                (customer_name, show_id, seat_id, booking_reference)
            )
        show = connection.execute("""
            SELECT movies.title, shows.show_date, shows.show_time
            FROM shows
            JOIN movies ON shows.movie_id = movies.id
            WHERE shows.id = ?
        """, (show_id,)).fetchone()

        seat_names = []

        for seat_id in seat_ids:
            seat = connection.execute(
                "SELECT * FROM seats WHERE id = ?",
                (seat_id,)
            ).fetchone()

            seat_names.append(seat["row_letter"] + str(seat["seat_number"]))

        total_price = len(seat_ids) * 300    
        connection.commit()

    except sqlite3.IntegrityError:
        # undo the booking if a seat is unavailable
        connection.rollback()
        return render_template("message.html",
                       message="One of the selected seats is unavailable or invalid",
                       status="error")

    

    finally:
        connection.close()

    return render_template("confirmation.html",
                       customer_name=customer_name,
                       show=show,
                       seat_names=seat_names,
                       total_price=total_price,
                       booking_reference=booking_reference)

@app.route("/edit", methods=["POST"])
def edit():
    reference = request.form.get("reference", "").strip().upper()
    new_name = request.form.get("new_name", "").strip()

    if not reference:
        return render_template("message.html",
                       message="Missing booking reference.",
                       status="error")

    if not valid_name(new_name):
        return render_template("message.html",
                       message="Please enter a valid name.",
                       status="error")

    connection = sqlite3.connect("cinema.db")

    result = connection.execute(
        "UPDATE bookings SET customer_name = ? WHERE booking_reference = ?",
        (new_name, reference)
    )

    connection.commit()
    connection.close()

    if result.rowcount == 0:
        return render_template("message.html",
                       message="Booking not found.",
                       status="error")

    return render_template("message.html",
                       message="Booking updated successfully!",
                       status="success")

@app.route("/cancel", methods=["POST"])
def cancel():
    reference = request.form.get("reference", "").strip().upper()

    if not reference:
        return render_template("message.html",
                       message="Missing booking reference.",
                       status="error")

    connection = sqlite3.connect("cinema.db")
    # remove all seats belonging to this reservation
    result = connection.execute(
        "DELETE FROM bookings WHERE booking_reference = ?",
        (reference,)
    )

    connection.commit()
    connection.close()

    if result.rowcount == 0:
        return render_template("message.html",
                       message="Booking not found.",
                       status="error")

    return render_template("message.html",
                       message="Booking cancelled successfully!",
                       status="success")
