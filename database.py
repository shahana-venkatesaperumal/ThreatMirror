import sqlite3

DATABASE_NAME = "threatmirror.db"


def get_connection():
    return sqlite3.connect(DATABASE_NAME)


def create_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS incidents (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        attack_type TEXT NOT NULL,

        threat_level TEXT NOT NULL,

        risk_score INTEGER,

        recommendation TEXT,

        incident_status TEXT,
 
        source_ip TEXT,

        action_taken TEXT,

        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP

    )
    """)

    conn.commit()
    conn.close()
