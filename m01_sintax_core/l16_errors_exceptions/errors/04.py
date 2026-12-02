try:
    result = 10 / 2
except ZeroDivisionError:
    print("Ошибка: деление на ноль.")
else:
    print(f"Результат: {result}")

print("===============")

try:
    result = 10 / 0
except ZeroDivisionError:
    print("Ошибка: деление на ноль.")
finally:
    print("Этот блок выполняется всегда.")

print("===============")

try:
    result = 10 / 2
except ZeroDivisionError:
    print("Ошибка: деление на ноль.")
else:
    print(f"Результат: {result}")
finally:
    print("Этот блок выполняется всегда.")

print("===============")

try:
    file = open("non_existent_file.txt", "r")
    content = file.read()
except FileNotFoundError:
    print("Ошибка: файл не найден.")
except IOError:
    print("Ошибка: ошибка ввода-вывода.")
else:
    print(content)
finally:
    if 'file' in locals() and not file.closed:
        file.close()
        print("Файл закрыт.")

print("===============")