# Обработка ошибок при работе с файлами

# Напишите программу, которая открывает файл example.txt в режиме добавления, записывает в него строку "Новая линия.".
# Нужно корректно обрабатывать исключение FileNotFoundError, закрывая файл в любом случае.

# Напишите тут ваш код

file = None

try:
    file = open('example.txt', 'a')
    file.write("\n" + "Новая линия.")
except FileNotFoundError:
    print("Ошибка: файл не найден")
finally:
    if file is not None:
        file.close()