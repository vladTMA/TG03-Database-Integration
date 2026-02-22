# exports/export_weather.py
import csv
import os
import sqlite3

EXPORT_DIR = "exports"

def export_weather():
    os.makedirs(EXPORT_DIR, exist_ok=True)

    filename = os.path.join(EXPORT_DIR, "weather_export.csv")

    conn = sqlite3.connect("bot.db")
    cur = conn.cursor()

    cur.execute("""
        SELECT student_id, city, temperature, feels, humidity, wind, description, timestamp
        FROM weather_history
        ORDER BY timestamp
    """)

    rows = cur.fetchall()
    conn.close()

    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "student_id", "city", "temperature", "feels",
            "humidity", "wind", "description", "timestamp"
        ])

        for row in rows:
            writer.writerow(row)

    return filename
