import requests

# Прокси сервер и порт
proxy = {
    'http': 'http://your_proxy_server:port',
    'https': 'https://your_proxy_server:port'
}

# URL для отправки GET-запроса
url = 'http://example.com'

try:
    response = requests.get(url, proxies=proxy)
    print(response.status_code)
    print(response.text)
except requests.exceptions.RequestException as e:
    print(f"An error occurred: {e}")