# db.py
import sqlite3

# --- Создаём базы данных студентов и погоды ---
def init_db():
    conn = sqlite3.connect('bot.db')
    cur = conn.cursor()

    # Включаем поддержку внешних ключей
    cur.execute("PRAGMA foreign_keys = ON")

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

    cur.execute('''
       CREATE TABLE IF NOT EXISTS weather_history (
       ID INTEGER PRIMARY KEY AUTOINCREMENT,
       student_id INTEGER,
       city TEXT NOT NULL,
       temperature REAL NOT NULL,
       feels REAL NOT NULL,
       humidity REAL NOT NULL,
       wind REAL NOT NULL, 
       description TEXT NOT NULL,
       timestamp TEXT NOT NULL,
       FOREIGN KEY(student_id) REFERENCES students(ID)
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

# --- Получаем историю погоды ---
def get_weather_history(student_id):
    conn = sqlite3.connect('bot.db')
    cur = conn.cursor()

    cur.execute("SELECT * FROM weather_history WHERE student_id = ?", (student_id,))
    rows = cur.fetchone()

    conn.close()
    return rows

# --- Сохраняем погоду ---
def save_weather(student_id, city, temperature, feels, humidity, wind, description, timestamp):
    conn = sqlite3.connect('bot.db')
    cur = conn.cursor()

    cur.execute('''
     INSERT INTO weather_history 
     (student_id, city, temperature, feels, humidity, wind, description, timestamp)    
     VALUES (?, ?, ?, ?, ?, ?, ?, ?)
     ''', (student_id, city, temperature, feels, humidity, wind, description, timestamp))

    conn.commit()
    conn.close()

def get_cities_from_weather_history():
    conn = sqlite3.connect('bot.db')
    cur = conn.cursor()

    cur.execute("SELECT DISTINCT city FROM weather_history ORDER BY city")
    rows = cur.fetchall()

    conn.close()
    return [row[0] for row in rows]

def debug_weather_history():
    import sqlite3
    conn = sqlite3.connect("bot.db")
    cur = conn.cursor()

    cur.execute("SELECT * FROM weather_history")
    rows = cur.fetchall()

    conn.close()
    return rows

def get_cities_from_students():
    conn = sqlite3.connect("bot.db")
    cur = conn.cursor()

    cur.execute("SELECT DISTINCT city FROM students")
    rows = cur.fetchall()

    conn.close()

    # rows = [('Москва',), ('Псков',), ...]
    return [r[0] for r in rows]


