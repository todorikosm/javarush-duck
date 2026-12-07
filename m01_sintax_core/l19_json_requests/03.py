# Для записи объекта в файл нужно вызвать метод json.dump().
# При работе с файлами важно использовать обработку исключений, чтобы корректно обрабатывать возможные ошибки.
# Вот пример:

import json

# Пример объекта для сериализации
data = {
    "name": "Bob",
    "age": 25,
    "is_student": True,
    "courses": ["History", "Literature"],
    "address": {
        "city": "Los Angeles",
        "zip_code": "90001"
    }
}

# Запись объекта Python в файл JSON с обработкой исключений
try:
    with open('data.json', 'w') as file:
        json.dump(data, file, indent=4)
    print("Данные успешно записаны в файл.")
except IOError:
    print("Ошибка при записи в файл.")
except json.JSONEncodeError:
    print("Ошибка при кодировании JSON.")