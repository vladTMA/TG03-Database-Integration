# exports/export_all.py
from exports.export_students import export_students
from exports.export_weather import export_weather

print("Экспорт студентов:", export_students())
print("Экспорт погоды:", export_weather())
