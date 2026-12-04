import os

# Проверка существования файла
if os.path.exists('example.txt'):
    print("File exists")
else:
    print("File does not exist")
    # Если файл не существует, программа выполнит действия, описанные в блоке else.
    # Например, можно вывести предупреждение, создать новый файл или выйти из программы.


# Проверка — это директория или нет
if os.path.isdir('example_directory'):
    print("Это директория")
else:
    print("Это не директория")


# Проверка — это файл или нет
if os.path.isfile('example_file'):
    print("Это файл")
else:
    print("Это не файл")


# Функция splitext() делит имя файла на две части и возвращает список из двух элементов: имени и расширения.
# Получение расширения файла
file_path = 'example.txt'
file_extension = os.path.splitext(file_path)[1]
print(f"Расширение файла: {file_extension}")


# Получение имени файла без расширения
file_path = 'example.txt'
file_name = os.path.splitext(os.path.basename(file_path))[0]
print(f"Имя файла без расширения: {file_name}")


# Функция basename() возвращает только имя файла, отрезая весь путь к нему.
# Получение имени файла из пути
file_path = '/path/to/example.txt'
file_name = os.path.basename(file_path)
print(f"Имя файла: {file_name}")


# Также легко получить только директорию из имени файла с помощью функции dirname().
# Получение директории из пути
file_path = '/path/to/example.txt'
directory = os.path.dirname(file_path)
print(f"Директория: {directory}")


# Объединение путей
directory = '/path/to'
file_name = 'example.txt'
full_path = os.path.join(directory, file_name)
print(f"Полный путь: {full_path}")


# Объединение путей платформенно-независимым способом
directory = 'some_directory'
file_name = 'example.txt'
full_path = os.path.join(directory, file_name)
print(f"Полный путь: {full_path}")


# Получение абсолютного пути
relative_path = 'example.txt'
absolute_path = os.path.abspath(relative_path)
print(f"Абсолютный путь: {absolute_path}")
