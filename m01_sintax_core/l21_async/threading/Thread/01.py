import threading

def worker():
    print("Worker thread is running")

# Создание нового потока
t = threading.Thread(target=worker) # создали новый объект потока
t.start() #Запустили поток
print("#Запустили поток")
t.join() # Ожидаем завершения потока
print("Main thread is finished")


# После вызова метода start, функция worker начнёт своё исполнение.
# Или, если точнее, её поток будет добавлен в список активных потоков.