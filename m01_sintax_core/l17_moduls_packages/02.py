import math

# Получаем атрибут sqrt из модуля math
sqrt_function = getattr(math, 'sqrt')

print(sqrt_function(25))  # Вывод: 5.0

# Пытаемся получить несуществующий атрибут, возвращаем значение по умолчанию
non_existent_attr = getattr(math, 'non_existent', 'default_value')

print(non_existent_attr)  # Вывод: default_value