# Сериализация помощью pickle

# Напишите программу, которая сериализует и десериализует объект Python с использованием модуля pickle.
# Объектом для сериализации будет словарь, содержащий информацию о студенте: имя, возраст и статус студента.

import pickle

# Объект для сериализации
student_info = {
    'name': 'John Doe',
    'age': 20,
    'status': 'student'
}

# Напишите тут ваш код
with open('student_info.pkl', 'wb') as f:
    pickle.dump(student_info, f)

with open('student_info.pkl', 'rb') as f:
    loaded_data = pickle.load(f)
    print(loaded_data)
