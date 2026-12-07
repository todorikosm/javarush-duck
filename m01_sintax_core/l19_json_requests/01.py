# Для сериализации объекта в строку нужно просто передать его в функцию json.dumps().

import json

# Пример объекта для сериализации
data = {
    "name": "Alice",
    "age": 30,
    "is_student": False,
    "courses": ["Math", "Science"],
    "address": {
        "city": "New York",
        "zip_code": "10001"
    }
}

# Преобразование объекта Python в строку JSON
json_string = json.dumps(data, indent=4)
print("Сериализованные данные (JSON):", json_string)