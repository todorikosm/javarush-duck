# Сериализация списка в файл

# Напишите программу, которая сериализует список в файл с использованием модуля pickle,
# а затем десериализует этот список из файла.

import pickle

# Пример списка для сериализации
data = [1, 2, 3, 'a', 'b', 'c']

# Напишите тут ваш код

# Сериализация списка в файл
with open('list.pkl', 'wb') as f:
    pickle.dump(data, f)

# Десериализация списка из файла
with open('list.pkl', 'rb') as file:
    loaded_data = pickle.load(file)

print(loaded_data)
