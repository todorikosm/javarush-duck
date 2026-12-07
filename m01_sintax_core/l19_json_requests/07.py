from xml.etree.ElementTree import indent

import requests

response = requests.get("https://fakestoreapi.com/products")

if response.status_code == 200:
    print(response.text)
else:
    print("Что-то пошло не так")

print(response.json())
print(response.text)