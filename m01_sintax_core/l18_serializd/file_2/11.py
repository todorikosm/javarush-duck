# Сериализация словаря в строку

# Напишите программу, которая сериализует словарь в строку с использованием модуля pickle,
# а затем десериализует этот словарь из строки.

import base64
import pickle

# Пример словаря для сериализации
data = {
    'name': 'Alice',
    'age': 30,
    'city': 'Wonderland'
}

# Сериализация словаря в строку: pickle.dumps() возвращает байты,
# base64 превращает их в обычную строку str из печатных символов
serialized_bytes = pickle.dumps(data)
serialized_data = base64.b64encode(serialized_bytes).decode('ascii')

# Десериализация словаря из строки: строку переводим обратно в те же байты
# и передаём их в pickle.loads()
deserialized_data = pickle.loads(base64.b64decode(serialized_data.encode('ascii')))

# Вывод результата для проверки
print("Serialized data:", serialized_data)
print("Type of serialized data:", type(serialized_data).__name__)
print("Deserialized data:", deserialized_data)
print("Dictionaries are equal:", deserialized_data == data)