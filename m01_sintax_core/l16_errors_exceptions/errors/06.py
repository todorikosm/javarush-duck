def convert_and_sum(str1, str2):
    try:
        num1 = int(str1)
        num2 = int(str2)
        return num1 + num2
    except ValueError:
        return "Некорректное значение"

# Пример использования функции:
print(convert_and_sum("10", "20"))  # Ожидаемый результат: 30
print(convert_and_sum("a", "20"))  # Ожидаемый результат: Некорректное значение