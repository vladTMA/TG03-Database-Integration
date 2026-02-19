# test_db.py
import sqlite3
from db import init_db, save_student, get_all_students, get_city_from_db, clear_students_table

def test_database():
    print("=== ТЕСТ БАЗЫ ДАННЫХ ===")

    # 1. Создаём базу
    print("Создание базы...")
    init_db()

    # 2. Очищаем таблицу
    print("Очистка таблицы...")
    clear_students_table()

    # 3. Добавляем тестового студента
    print("Добавление тестового студента...")
    save_student(
        name="Test User",
        age=20,
        city="Penza",
        grade=3,
        chat_id=999999
    )

    # 4. Проверяем вывод всех студентов
    print("\nВсе студенты в базе:")
    students = get_all_students()
    for s in students:
        print(s)

    # 5. Проверяем поиск города по chat_id
    print("\nПроверка get_city_from_db:")
    city = get_city_from_db(999999)
    print("Город найден:", city)

    print("\n=== ТЕСТ ЗАВЕРШЁН ===")


if __name__ == "__main__":
    test_database()
