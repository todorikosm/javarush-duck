# Для получения объекта из строки нужно просто передать JSON-строку, содержащую описание объекта, в метод json.loads().

import json

# Пример строки JSON для десериализации
json_string = ''' { "name": "Alice", 
                    "age": 30, 
                    "is_student": false, 
                    "courses": ["Math", "Science"], 
                    "address": { "city": "New York", "zip_code": "10001" } 
                    } '''

# Преобразование строки JSON в объект Python
data = json.loads(json_string)
print("Десериализованные данные (Python):", data)
