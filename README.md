# Theatre Ticketing

A local theatre booking desk app built with FastAPI, SQLite, and Streamlit. It lets an operator add a movie with multiple showtimes, check available seats, and book seats for a specific show.

## Run locally

Open PowerShell in the folder containing `Backend.py` and `Frontend.py`. Install the dependencies in a virtual environment.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install fastapi uvicorn streamlit requests
```

Start the API in the first terminal.

```powershell
.\.venv\Scripts\python.exe -m uvicorn Backend:app --reload
```

Start the Streamlit dashboard in a second terminal from the same folder.

```powershell
.\.venv\Scripts\python.exe -m streamlit run Frontend.py
```

Open the [dashboard](http://localhost:8501) or the [interactive API docs](http://127.0.0.1:8000/docs).

**Database setup** — If your copy of `sqldatabse.py` still creates the `shows` table without `available_seats`, add `available_seats INTEGER,` after `total_seats INTEGER,` before the first run with a fresh database. If an existing database is missing that column, update its schema before using it.

## Booking workflow

1. Choose **Add Movie** and enter the movie name, genre, showtimes, and seat capacity.
2. Choose **View Movie** and enter its movie ID to see the showtimes, actual show IDs, and available seats. On a fresh database, the first movie has ID `1`.
3. Choose **Book Movie** and enter the show ID and the number of seats. Open **View Movie** again to check the updated availability.

## API endpoints

| Method | Endpoint | Purpose |
| --- | --- | --- |
| POST | `/entry` | Add a movie and its shows. |
| GET | `/shows/{movie_id}` | List shows and seat counts for a movie. Pass `?show_id=<id>` for one show. |
| POST | `/booking` | Book seats using `show_id` and `booked_seats`. |

## Project files

| File | Purpose |
| --- | --- |
| `Backend.py` | FastAPI routes and booking logic |
| `Frontend.py` | Streamlit dashboard and API requests |
| `sqldatabse.py` | SQLite connection and table setup |

**Known UI issue** — The current booking screen can show a success message for a rejected request. Use the API response or refreshed seat count to confirm the result.
