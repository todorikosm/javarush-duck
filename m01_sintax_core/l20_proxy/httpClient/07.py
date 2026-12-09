# Использование прокси-сервера с модулем http.client

# Напишите программу, которая отправляет GET-запрос через прокси-сервер с использованием библиотеки http.client.

# Напишите тут ваш код

import http.client

proxy_host = '10.10.1.10'
proxy_port = 3128
dest_url = 'httpbin.org'
dest_path = '/ip'

# Создание соединения с прокси-сервером
conn = http.client.HTTPConnection(proxy_host, proxy_port)

# Формирование и отправка запроса
conn.set_tunnel(dest_url)
conn.request('GET', dest_path)

response = conn.getresponse()
response.read()

conn.close()