# Иногда важно сохранить информацию о стек-трейсе в лог-файле для дальнейшего анализа.
# Это можно сделать, используя функции модуля traceback и стандартный модуль logging.

import logging
import traceback
import sys

logging.basicConfig(filename='error.log', level=logging.ERROR)

def function_c():
    return 1 / 0  # Это вызовет ZeroDivisionError

def function_b():
    function_c()

def function_a():
    try:
        function_b()
    except ZeroDivisionError as e:
        exc_type, exc_value, exc_tb = sys.exc_info()
        full_tb = traceback.format_exception(exc_type, exc_value, exc_tb)
        logging.error("Произошло исключение:\n%s", ''.join(full_tb))

function_a()