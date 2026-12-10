import sqlite3

DB_FILE = "chat.db"

def init_db():
    conn = sqlite3.connect(DB_FILE)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS messages(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id TEXT,
            role TEXT,
            text TEXT
        )
""")
    conn.commit()
    conn.close()


def save_messages(session_id,role,text):
    conn = sqlite3.connect(DB_FILE)
    conn.execute(
        "INSERT INTO messages(session_id,role,text) VALUES (?,?,?)",
        (session_id,role,text),
    ).fetchall()
    conn.commit()
    conn.close()

def get_history(session_id):
    conn = sqlite3.connect(DB_FILE)
    rows = conn.execute(
        "SELECT role, text FROM messages WHERE session_id = ? ORDER BY id",
        (session_id,),

    ).fetchall()
    conn.close()

    history =[]

    for role,text in rows:
        history.append({"role" : role,"parts" : [{"text" : text}]})
    return history





    