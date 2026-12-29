# OFFSCREEN - Cinema Seat Booking

    Student: Amir Ljuca
    Student ID: 1013250
    Course: Introduction to Programming
    University: International Balkan University

## Video Demonstration

Video link: [The OFFSCREEN demonstration](https://youtu.be/rtgXbXM_06Y)

## Project Description

OFFSCREEN is a cinema seat booking application I made, similar to Cineplexx.
On this website, customers can see which movies are currently showing,
check available showtimes, select seats and manage their bookings.

For the seat selection, I used different colors to show which seats are
available, selected or already booked (asked my sister for help
with choosing the colors because I'm colorblind).

When customers book their seats, they receive a booking reference code.
By entering that code on the My Bookings page, they can check their
movie details, screening time and reserved seats. They can also cancel
their reservation or change the name on the booking.

I used Python, Flask, HTML, CSS, JavaScript, SQLite and SQL to build
this project.

## How to Run

1. Download or clone the project.
2. Open the project folder in a terminal.
3. Install the required packages.

```bash
pip install -r requirements.txt
```

4. Start the application.

```bash
flask run
```

5. Open http://127.0.0.1:5000 in your browser.

The database is automatically created and filled with initial data
when the application starts for the first time.

## Project Files

### Python files

- app.py - Contains the Flask routes and handles the main functionality
  of the website, including booking, editing and cancelling reservations.

- helpers.py - Contains three functions for searching movies, generating
  booking references and checking customer names.

- init_db.py - Creates the database and adds the movies, showtimes
  and seats when the tables are empty.

### Database

- schema.sql - Contains the structure of the database and its four tables.

### Templates

- layout.html - Contains the navigation bar and footer shared by all pages.
- index.html - The homepage that displays three random movies.
- movies.html - Displays all movies and includes the search bar.
- book.html - Shows the selected movie and its available showtimes.
- seats.html - Displays the seats and allows customers to select them.
- confirmation.html - Shows the reservation details after booking.
- bookings.html - Allows customers to find, edit or cancel their booking.
- message.html - Displays success and error messages.

### Static files

- style.css - Controls the appearance and layout of the website.
- script.js - Handles seat selection and calculates the total ticket price.
- images/ - Contains the movie posters.

### Other files

- requirements.txt - Contains the Python packages needed to run the project.
- .gitignore - Prevents unnecessary files from being uploaded to GitHub.
- AI_Log.md - Documents how AI was used during development.

## Database Design

I used SQLite for the database. It contains four tables:

- movies - Stores the movie title, genre, duration and poster filename.
- shows - Stores the date and time of each movie screening.
- seats - Stores the row letter and number of each seat.
- bookings - Stores the customer's name, booking reference, screening ID
and seat ID.

The tables are connected using foreign keys. Each movie can have multiple
screenings, and each screening can have multiple reservations.

I used a UNIQUE constraint on show_id and seat_id to prevent two customers
from booking the same seat for the same screening.

## Algorithm

I used linear search for the movie search feature. The algorithm goes
through each movie and checks whether its title contains the text entered
by the customer.

Both the search text and movie title are converted to lowercase so that
capital letters don't affect the results.

I chose linear search because it is simple to understand and works well
with the small number of movies in my application.

## Design Decisions

I wanted the website to be simple and easy to use. I chose a dark
background with red buttons because it reminds me of a cinema. (or so my sister said I really can't see red)

I used booking references so customers can manage their reservations
without creating an account.

Another decision was to use different colors for the seats. Gray means
available, green means selected and red means booked.

I also used a shared HTML layout so I wouldn't have to repeat the
navigation bar and footer on every page.

## Random

If you got to this part here's a heart <3