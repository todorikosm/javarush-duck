import threading

def worker(number, text):
    print(f"Worker {number}: {text}")

# Создание нового потока с аргументами
t = threading.Thread(target=worker, args=(1, "Hello"))
t.start()
t.join()

# Для передачи параметров в новый поток нужно просто указать их в виде кортежа и присвоить параметру args.
# При вызове функции, которая была указана в target, параметры будут переданы автоматически.