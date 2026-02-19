# 📘 **README.md (версия 1.0.0)**

# 📘 TG03 — Telegram Bot with SQLite Integration

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Aiogram](https://img.shields.io/badge/Aiogram-3.x-2CA5E0)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57)
![Aiohttp](https://img.shields.io/badge/Aiohttp-HTTP%20Client-orange)
![dotenv](https://img.shields.io/badge/dotenv-Environment%20Vars-green)

![License](https://img.shields.io/badge/License-MIT-yellow)
![Status](https://img.shields.io/badge/Version-1.0.0-brightgreen)
![Platform](https://img.shields.io/badge/Platform-Telegram-blue)


Небольшой учебный проект Telegram‑бота на **Aiogram 3.x**, который собирает анкету пользователя, сохраняет данные в **SQLite**, выводит список студентов и показывает погоду по сохранённому городу.

Проект демонстрирует:

- работу с FSM (Finite State Machine),
- интеграцию с SQLite,
- запросы к внешнему API (OpenWeather),
- модульную архитектуру,
- тестирование базы данных.

---

## 🚀 Функциональность

### ✔ Анкета пользователя (FSM)
Бот задаёт вопросы:

1. Имя  
2. Возраст  
3. Город  
4. Курс (grade)

После заполнения данные сохраняются в базу.

### ✔ Получение погоды
Команда:

```
/weather
```

Бот берёт город из базы и делает запрос к OpenWeather API.

### ✔ Вывод всех студентов
Команда:

```
/students
```

Показывает всех пользователей, которые проходили анкету.

### ✔ Очистка таблицы (в тестах)
Функция `clear_students_table()` очищает таблицу для повторяемых тестов.

---

## 🗂 Структура проекта

```
TG03-Database-Integration/
│
├── main.py               # Логика Telegram-бота
├── db.py                 # Работа с SQLite
├── town_weather.py       # Запросы к OpenWeather API
├── test_db.py            # Тестирование базы данных
├── .env                  # API ключи
└── README.md             # Документация
```

---

## 🔧 Установка и запуск

### 1. Клонировать проект

```bash
git clone https://github.com/username/TG03-Database-Integration.git
cd TG03-Database-Integration
```

### 2. Установить зависимости

```bash
pip install -r requirements.txt
```

### 3. Создать файл `.env`

```
OPENWEATHER_API_KEY=ваш_ключ
```

### 4. Запустить бота

```bash
python main.py
```

---

## 🧪 Тестирование базы данных

Запуск теста:

```bash
python test_db.py
```

Тест проверяет:

- создание базы,
- очистку таблицы,
- добавление студента,
- вывод всех студентов,
- поиск города по chat_id.

---

## 🛠 Используемые технологии

| Технология | Назначение |
|-----------|------------|
| **Python 3.10+** | Основной язык |
| **Aiogram 3.x** | Telegram Bot API |
| **SQLite** | Локальная база данных |
| **Aiohttp** | HTTP‑запросы к OpenWeather |
| **dotenv** | Работа с переменными окружения |

---

## 📄 Пример ответа бота

```
Спасибо! Анкета сохранена.

Имя: Владимир
Возраст: 25
Город: Пенза
Курс: 3
```

Команда `/weather`:

```
Погода в Пенза:
Температура: -2°C
Влажность: 80%
Ветер: 3 м/с
Описание: пасмурно
```

---

## 📌 Планы по улучшению

- Добавить редактирование анкеты  
- Inline‑кнопки для выбора города  
- Экспорт студентов в CSV  
- Админ‑панель  
- Docker‑контейнер  

---
