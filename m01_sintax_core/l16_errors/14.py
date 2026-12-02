# Напишите функцию divide_numbers, которая принимает два аргумента и делит первое число на второе.
# Если возникает исключение ZeroDivisionError, перехватите его и выведите стек-трейс, используя модуль traceback.

import traceback

def divide_numbers(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        traceback.print_exc()

# Пример вызова функции
divide_numbers(10, 0)