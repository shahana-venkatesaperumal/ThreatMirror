import sqlite3

DATABASE_NAME = "threatmirror.db"


def log_incident(
        attack_type,
        threat_level,
        risk_score,
        recommendation,
        incident_status,
        source_ip="Unknown",
        action_taken="Monitoring"):

    conn = sqlite3.connect(DATABASE_NAME)

    cursor = conn.cursor()

    cursor.execute("""

        INSERT INTO incidents(

            attack_type,
            threat_level,
            risk_score,
            recommendation,
            incident_status,
            source_ip,
            action_taken

        )

        VALUES(?,?,?,?,?,?,?)

    """, (

        attack_type,
        threat_level,
        risk_score,
        recommendation,
        incident_status,
        source_ip,
        action_taken

    ))

    conn.commit()

    conn.close()



def get_recent_incidents(limit=10):

    conn = sqlite3.connect(DATABASE_NAME)

    cursor = conn.cursor()

    cursor.execute("""

        SELECT

        timestamp,
        attack_type,
        threat_level,
        risk_score,
        source_ip,
        action_taken

        FROM incidents

        ORDER BY id DESC

        LIMIT ?

    """, (limit,))


    data = cursor.fetchall()

    conn.close()

    return data
def get_latest_incident():

    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            attack_type,
            threat_level,
            risk_score,
            recommendation,
            incident_status,
            source_ip,
            action_taken
        FROM incidents
        ORDER BY id DESC
        LIMIT 1
    """)

    row = cursor.fetchone()

    conn.close()

    return row
