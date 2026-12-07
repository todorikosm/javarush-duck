import http.client

# Создание HTTP-подключения
conn = http.client.HTTPConnection("example.com")

# Отправка GET-запроса
conn.request("GET", "/")

# Получение ответа
response = conn.getresponse()
print(response.status, response.reason)

# Закрытие подключения
conn.close()