# Пример анализа переупакованных исключений:

class EmptyVariableError(Exception):
    pass

def check_non_empty(value):
    if value == "":
        raise ValueError("The variable is empty")

try:
    check_non_empty("")
except ValueError as e:
    raise EmptyVariableError("Empty variable detected") from e