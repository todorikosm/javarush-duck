# В этом примере каждый поток обрабатывает запрос для своего пользователя.
# Значение user_data.user уникально для каждого потока.


import threading
# Создание объекта ThreadLocal
user_data = threading.local()
def process_request(user):
    # Присвоение значения локальной переменной потока
    user_data.user = user
    handle_request()

def handle_request():
    # Доступ к локальной переменной потока
    print(f'Handling request for user: {user_data.user}')

threads = []
users = ['Alice', 'Bob', 'Charlie']
for user in users:
    t = threading.Thread(target=process_request, args=(user,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()