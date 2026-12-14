import sqlite3
from datetime import datetime

DB_NAME = "fireshield.db"

def create_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS detection_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            file_name TEXT,
            detection_type TEXT,
            total_detections INTEGER,
            confidence_threshold REAL,
            detection_time TEXT
        )
    """)

    conn.commit()
    conn.close()

def save_detection(file_name, detection_type, total_detections, confidence):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO detection_history
        (file_name, detection_type, total_detections,
         confidence_threshold, detection_time)
        VALUES (?, ?, ?, ?, ?)
    """, (
        file_name,
        detection_type,
        total_detections,
        confidence,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()

def get_history():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM detection_history
        ORDER BY id DESC
    """)

    records = cursor.fetchall()
    conn.close()

    return records