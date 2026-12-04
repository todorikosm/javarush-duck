# Проверка существования файла

# Напишите программу, которая проверяет, существует ли файл example.txt, и если существует, удаляет его.

# Напишите тут ваш код

import os

file = 'source.txt'

if os.path.exists(file):
    print("File exists")
    os.remove(file)
    print("File is deleted")
else:
    print("File does not exist")