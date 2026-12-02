import traceback

def function_c():
    return 1 / 0  # Это вызовет ZeroDivisionError

def function_b():
    function_c()

def function_a():
    try:
        function_b()
    except ZeroDivisionError as e:
        print("Произошло исключение:")
        traceback.print_exc()  # Эта функция печатает стек-трейс текущего исключения в стандартный поток ошибок.

function_a()