# Создание и удаление директорий

# Напишите программу, которая создает новую директорию new_directory.
# Затем создает вложенную директорию parent_directory/child_directory.
# А затем удаляет созданные директории.

import os
import shutil

# Создание директории new_directory
# Напишите тут ваш код
os.mkdir('new_directory')
print("Директория 'new_directory' создана")

# Создание вложенной директории parent_directory/child_directory
# Напишите тут ваш код
os.makedirs('parent_directory/child_directory')
print("Вложенные директории 'parent_directory/child_directory' созданы")

# Удаление директории new_directory
# Напишите тут ваш код
os.rmdir('new_directory')
print("Директория 'new_directory' удалена")

# Удаление вложенной директории parent_directory/child_directory
# Напишите тут ваш код
shutil.rmtree('parent_directory')
print("Директория 'parent_directory' и все её содержимое удалены")