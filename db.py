# db.py
import sqlite3

# --- Создаём базу данных ---
def init_db():
    conn = sqlite3.connect('bot.db')
    cur = conn.cursor()

    cur.execute('''
    CREATE TABLE IF NOT EXISTS students (
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    NAME TEXT NOT NULL,
    AGE INTEGER NOT NULL,
    CITY TEXT NOT NULL,
    GRADE INTEGER NOT NULL,
    chat_id INTEGER
    )
    ''')

    conn.commit()
    conn.close()


# --- Сохраняем данные студента ---
def save_student(name, age, city, grade, chat_id):
    conn = sqlite3.connect('bot.db')
    cur = conn.cursor()

    cur.execute(''' 
        INSERT INTO students (NAME, AGE, CITY, GRADE, chat_id) 
        VALUES (?, ?, ?, ?, ?) 
    ''', (name, age, city, grade, chat_id))

    conn.commit()
    conn.close()

# --- Вызываем город из базы ---
def get_city_from_db(chat_id):
    con = sqlite3.connect('bot.db')
    cur = con.cursor()

    cur.execute("SELECT CITY FROM students WHERE chat_id = ?", (chat_id,))
    row = cur.fetchone()

    con.close()

    return row[0] if row else None


# --- Выводим всех студентов из базы ---
def get_all_students():
    con = sqlite3.connect('bot.db')
    cur = con.cursor()
    cur.execute("SELECT NAME, AGE, CITY, GRADE, chat_id From students")
    rows = cur.fetchall()

    con.close()
    return rows

def clear_students_table():
    con = sqlite3.connect('bot.db')
    cur = con.cursor()

    cur.execute("DELETE FROM students") # очищаем строки
    con.commit()

    con.close()