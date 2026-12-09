# Создание сокет-сервера

# Напишите программу, которая создает сокет-сервер, принимает входящие соединения от клиентов и отвечает им "Hello, client!".

# Напишите тут ваш код

import socket

# Создание сокета
server_socket = socket.socket()

# Связываем сокет с хостом и портом
server_socket.bind(('localhost', 12345))

# Прослушиваем входящее соединение
server_socket.listen(5)
print("Сервер ожидает соединения")

# Принятие нового соединения
client_socket, client_address = server_socket.accept()
print(f"Соединение установлено с {client_address}")

# Получение данных от клиента
data = client_socket.recv(1024)
print(f"Получено: {data.decode('utf-8')}")

# Отправка данных клиенту
client_socket.sendall(b'Hello, client!')

# Закрытие соединения с клиентом
client_socket.close()