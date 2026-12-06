# Выполнение GET-запроса с использованием http.client

# Напишите программу, которая выполняет GET-запрос на сервер, читает и выводит ответ.
# Программа должна обрабатывать возможные ошибки.

# Напишите тут ваш код

import http.client

conn = None

try:
    conn = http.client.HTTPConnection("https://fakestoreapi.com/")

    conn.request("GET", "/products")

    response = conn.getresponse()

    print(response.status, response.reason)

    data = response.read().decode('utf-8')
    print(data)
    conn.close()
except http.client.HTTPException as e:
    print("HTTP error occurred:", e)
except Exception as e:
    print("An error occurred:", e)
finally:
    while conn:
        conn.close()

