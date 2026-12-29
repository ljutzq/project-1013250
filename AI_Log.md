# AI log

Amir Ljuca · 1013250 · Introduction to Programming

I asked all of these questions while working on OFFSCREEN. Each entry summarizes what I asked, what I used from ChatGPT and what I changed or tested in the app.

## 27 December 2026 — ChatGPT

| Prompt summary | What I used from ChatGPT | What I changed or checked |
| --- | --- | --- |
| How do I run Flask on Windows? Why won’t my virtual environment start? | I followed the setup steps and used the explanation of where Windows stores the Python executable. | I set up the virtual environment in VS Code, installed Flask and opened the site in my browser. |
| Can you resize my six posters to fit a 2:3 frame? Why are the movie cards uneven? | I used the resized posters and two example cards. We also found that some cards were nested inside others. | I chose the films, supplied the posters, added the other four cards and checked the layout of all six. |
| How do the database tables fit together? Can the same seat be free for a different screening? | I used the explanation of how bookings link seats to screenings and the database rule that prevents two bookings for the same seat at the same screening. | I checked E3 and E4. Both seats were booked for screening 4 and still available for screening 5. |
| Why does SQLite say I have four values for three columns? | We compared the values in the `INSERT` statement with the column list. The booking reference was in the values but missing from the list. | I added `booking_reference` to the column list. I booked A1 and A2 together and confirmed that they shared one reference and cost 600 MKD in total. |
| How does the movie search work? | I used the `linear_search()` function and the explanation of why it converts both the movie title and the search text to lowercase. | I moved the search from `confirm()` to `movies()`. I tested it with “Spider-Man” and a search that returned no matches. |

## 29 December 2026 — ChatGPT

| Prompt summary | What I used from ChatGPT | What I changed or checked |
| --- | --- | --- |
| Can I move the database setup into `init_db.py`? Where does `commit()` go? | I used the `initialize_database()` function, the checks for empty tables and the explanation of when to save the changes with `commit()`. | I combined the setup scripts and called the function from `app.py`. I also added *How High* back to the movie list and corrected its poster filename to `howhigh.jpg`. |
| Why is the footer halfway up short pages? How can I add space below Confirm Booking? | I used the suggested CSS changes for the footer and the spacing below the booking form. | I tried the first change and shared a screenshot when it didn’t work. I adjusted the CSS again and checked the page in my browser. |
