# Несколько блоков except

try:
    # Код, который может вызвать исключение
    result = int("abc")
except ValueError:
    print("Ошибка: некорректное значение.")
except ZeroDivisionError:
    print("Ошибка: деление на ноль.")



# Один блок except с кортежем исключений

try:
    # Код, который может вызвать исключение
    result = int("abc")
except (ValueError, ZeroDivisionError) as e:
    print(f"Произошла ошибка: {e}")



exception = None
try:
    # Код, который может вызвать исключение
    result = int("abc")
except ValueError as e:
    exception = e
    print("Ошибка: некорректное значение.")
except ZeroDivisionError as e:
    exception = e
    print("Ошибка: деление на ноль.")

print(exception)