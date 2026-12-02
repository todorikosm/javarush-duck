# Функция traceback.format_tb(tb)
# Эта функция возвращает форматированный список строк, представляющих трассировку стека.

import sys
import traceback

def function_c():
    return 1 / 0  # Это вызовет ZeroDivisionError

def function_b():
    function_c()

def function_a():
    try:
        function_b()
    except ZeroDivisionError:
        tb = sys.exc_info()[2]
        formatted_tb = traceback.format_tb(tb)
        print("Форматированный стек-трейс:")
        for line in formatted_tb:
            print(line, end="")

function_a()
