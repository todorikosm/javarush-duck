# Пример использования json:

import json

# Пример объекта для сериализации
data = {'name': 'Bob', 'age': 25, 'is_student': True}

# Сериализация объекта в строку JSON
json_string = json.dumps(data)
print(json_string)

# Сериализация объекта в файл JSON
with open('data.json', 'w') as file:
    json.dump(data, file)

# Десериализация объекта из строки JSON
loaded_data = json.loads(json_string)
print(loaded_data)

# Десериализация объекта из файла JSON
with open('data.json', 'r') as file:
    loaded_data = json.load(file)
print(loaded_data)