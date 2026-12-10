# Использование класса Timer

# Напишите программу, которая использует класс Timer для выполнения функции с задержкой
# и демонстрирует отмену таймера до его срабатывания.

# Напишите тут ваш код

import threading

def greet(name):
    print(f"Hello, {name}!")

# Создание таймера с аргументами
t = threading.Timer(3.0, greet, args=["Alice"])
t.start()
t.cancel()
