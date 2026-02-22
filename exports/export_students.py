# exports/export_students.py
import csv
import os
from db import get_all_students

EXPORT_DIR = "exports"

def export_students():
    os.makedirs(EXPORT_DIR, exist_ok=True)

    filename = os.path.join(EXPORT_DIR, "students_export.csv")

    students = get_all_students()

    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "age", "city", "grade", "chat_id"])

        for row in students:
            writer.writerow(row)

    return filename
