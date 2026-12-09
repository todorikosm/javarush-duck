import http.client
import json

# Напишите программу, которая выполняет POST-запрос на сервер с передачей данных и выводит ответ.
# Программа должна обрабатывать возможные ошибки.

def make_post_request(host, endpoint, data):
    # Соединение создаётся внутри try, поэтому заранее присваиваем None:
    # если создать его не удастся, в finally нечего будет закрывать
    connection = None
    try:
        # Установим соединение с хостом (timeout — чтобы не ждать ответа бесконечно)
        connection = http.client.HTTPConnection(host, timeout=10)

        # Преобразуем данные в формат JSON
        json_data = json.dumps(data)

        # Заголовки для POST-запроса
        headers = {'Content-type': 'application/json'}

        # Выполним POST-запрос
        connection.request('POST', endpoint, body=json_data, headers=headers)

        # Получим ответ
        response = connection.getresponse()

        # Считаем и вернем данные ответа
        return response.status, response.reason, response.read().decode()

    except Exception as e:
        # Обработка ошибок
        return None, None, f'Error: {e}'

    finally:
        # Закрытие соединения, если оно было создано
        if connection is not None:
            connection.close()


# Пример использования функции
host = 'example.com'
endpoint = '/api/data'
data = {'key': 'value'}

status, reason, response = make_post_request(host, endpoint, data)
print(f'Status: {status}')
print(f'Reason: {reason}')
print(f'Response: {response}')