# В этом примере функция hello будет вызвана через 5 секунд после запуска таймера.

import threading

def hello():
    print("Hello, world!")

# Создание таймера, который вызовет функцию hello через 5 секунд
t = threading.Timer(5.0, hello)
t.start()  # Запуск таймера