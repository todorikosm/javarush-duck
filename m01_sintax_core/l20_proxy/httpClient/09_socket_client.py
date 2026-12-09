# Создание сокет-клиента

# 1. Создать объект socket-клиента.
# 2. Установить соединение (connect) с IP-адресом и портом нашего socket-сервера.
# 3. Отправить (send) сообщение на сервер.
# 4. Получить (receive) данные от сервера.
# 5. Закрыть (close) соединение.

import socket

# Создание сокета
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Установка соединения с сервером
client_socket.connect(('localhost', 12345))

# Отправка данных на сервер
client_socket.sendall(b'Hello, server!')

# Получение данных от сервера
data = client_socket.recv(1024)
print(f"Получено от сервера: {data.decode('utf-8')}")

# Закрытие сокета
client_socket.close()