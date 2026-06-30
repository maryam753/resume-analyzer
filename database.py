import sqlite3
from datetime import datetime

def init_db():
    conn=sqlite3.connect('database.db')
    cursor=conn.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS history (
        id INTEGER PRIMARY KEY,
        filename TEXT,
        score INTEGER,
        reason TEXT,
        date TEXT
    )""")
    conn.commit()
    conn.close()

def save_analysis(filename,score,reason,date):
    conn=sqlite3.connect('database.db')
    cursor=conn.cursor()
    cursor.execute("INSERT INTO history (filename, score, reason, date) VALUES (?, ?, ?, ?)", 
               (filename, score, reason, date))
    conn.commit()
    conn.close()

def get_history():
    conn=sqlite3.connect('database.db')
    cursor=conn.cursor()
    cursor.execute("SELECT * FROM history ORDER BY id DESC")
    rows = cursor.fetchall()
    return rows

   

