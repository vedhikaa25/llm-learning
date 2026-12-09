import sqlite3

conn = sqlite3.connect("chat.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS messages(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        session_id TEXT,
        role TEXT,
        text TEXT
        )
""")

cursor.execute(
    "INSERT INTO messages (session_id,role,text) VALUES(?,?,?)",
    ("chat1","user","My name is Vedhikaa")
)

conn.commit()

cursor.execute("SELECT * FROM messages")
print(cursor.fetchall())
