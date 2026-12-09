from fastapi import FastAPI
from pydantic import BaseModel
from sqldatabse import get_connected

app = FastAPI()

class show(BaseModel):
    start : str
    end : str
    total_seats : int

class Entry(BaseModel):
    Movie : str
    genre : str
    Shows : list[show]

class Book(BaseModel):
    show_id : int
    booked_seats : int
    
@app.post('/entry')
def entries(entry : Entry):

    conn = get_connected()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO movies (name,genre) VALUES(?,?)",
        (entry.Movie, entry.genre)
    )
    
    movie_id = cursor.lastrowid

    for show in entry.Shows:
        cursor.execute(
            """INSERT INTO shows
                (movie_id,start,end,total_seats,available_seats)
                VALUES(?,?,?,?,?)""",
            (movie_id, show.start, show.end,show.total_seats, show.total_seats)
        )

    conn.commit()
    conn.close()

    return{"Message":"Entry recieved..."}

@app.post("/booking")
def booking(data: Book):

    conn = get_connected()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT available_seats
        FROM shows
        WHERE id = ?
    """, (data.show_id,))

    show_data = cursor.fetchone()

    if show_data is None:
        conn.close()
        return {"message": "Show not found"}

    if data.booked_seats <= 0:
        conn.close()
        return {"message": "Invalid seat count"}

    if show_data["available_seats"] < data.booked_seats:
        conn.close()
        return {"message": "Not enough seats available"}

    cursor.execute("""
        UPDATE shows
        SET available_seats = available_seats - ?
        WHERE id = ?
    """, (data.booked_seats, data.show_id))

    conn.commit()
    conn.close()

    return {
        "message": "Booking confirmed!",
        "booked_seats": data.booked_seats,
        "remaining_seats": show_data["available_seats"] - data.booked_seats
    }

@app.get("/shows/{movie_id}")
def view(movie_id: int, show_id: int = None):

    conn = get_connected()
    cursor = conn.cursor()

    if show_id is None:
        cursor.execute("""
            SELECT id AS show_id, start, end,
                   total_seats, available_seats
            FROM shows
            WHERE movie_id = ?
        """, (movie_id,))

        data = cursor.fetchall()

    else:
        cursor.execute("""
            SELECT movies.name, shows.id AS show_id,
                   shows.start, shows.end,
                   shows.total_seats, shows.available_seats
            FROM shows
            JOIN movies ON shows.movie_id = movies.id
            WHERE movies.id = ? AND shows.id = ?
        """, (movie_id, show_id))

        data = cursor.fetchone()

    conn.close()

    if data is None or data == []:
        return {"message": "No show found"}

    if show_id is None:
        return [dict(row) for row in data]

    return dict(data)