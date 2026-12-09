# Пример использования HTTPSConnection:

import http.client

# Создание подключения
conn = http.client.HTTPSConnection("jsonplaceholder.typicode.com")

# Отправка GET-запроса
conn.request("GET", "/posts/1")

# Получение ответа
response = conn.getresponse()
print(response.status, response.reason)

# Чтение и декодирование данных ответа
data = response.read().decode('utf-8')
print(data)

# Получение всех заголовков ответа
headers = response.getheaders()
for header in headers:
    print(f"{header[0]}: {header[1]}")

# Закрытие подключения
conn.close()