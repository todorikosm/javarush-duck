try:
    # Код, который может вызвать ValueError
    result = int("abc")
except ValueError as e:
    print(f"Произошла ошибка: {e}")
    print(f"Аргументы ошибки: {e.args}")
    print(f"Сообщение об ошибке: {str(e)}")


print("=================")


# Обработка нескольких исключений

try:
    # Код, который может вызвать несколько типов исключений
    result = 10 / 0
except (ValueError, ZeroDivisionError) as e:
    print(f"Произошла ошибка: {e}")
    print(f"Тип ошибки: {type(e)}")
    print(f"Аргументы ошибки: {e.args}")