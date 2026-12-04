# Получение списка файлов и директорий
# Напишите программу, которая выводит содержимое текущей рабочей директории и
# для каждого файла или директории указывает, является ли это файлом или директорией.
# Напишите тут ваш код

import os

contents = os.listdir('.')
print(f"Содержимое текущей директории: {contents}")

for item in contents:
    if os.path.isdir(item):
        print(f'{item} - Директория')
    elif os.path.isfile(item):
        print(f'{item} - Файл')
    else:
        print(f'{item} - Неизвестный тип')
