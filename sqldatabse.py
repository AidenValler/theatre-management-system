import sqlite3

def get_connected():
    conn = sqlite3.connect("theatre.db")
    conn.row_factory = sqlite3.Row
    return conn

def create_table():
    conn = get_connected()
    cursor = conn.cursor()

    cursor.execute("""CREATE TABLE IF NOT EXISTS movies(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    genre TEXT NOT NULL)
    """)

    conn.execute("PRAGMA foreign_keys = ON")
    
    cursor.execute("""CREATE TABLE IF NOT EXISTS shows(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    movie_id INTEGER, 
    start TEXT,
    end TEXT,
    total_seats INTEGER,
    FOREIGN KEY(movie_id) REFERENCES movies(id)
    )""")

    conn.commit()
    conn.close()

create_table()