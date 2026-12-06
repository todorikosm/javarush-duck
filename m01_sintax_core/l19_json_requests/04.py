# Чтение тоже очень простое — просто передаем файл в метод json.load(). Здесь также важно использовать обработку исключений:

import json

# Чтение объекта Python из файла JSON с обработкой исключений
try:
    with open('data.json', 'r') as file:
        data = json.load(file)
    print("Десериализованные данные из файла (Python):", data)
except IOError:
    print("Ошибка при чтении файла.")
except json.JSONDecodeError:
    print("Ошибка при декодировании JSON.")