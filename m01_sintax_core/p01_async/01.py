import http.client
import json

import requests


# Создать функцию, которая получает id пользователя и возвращает данные о нём(в виде словаря с ключами)
# firstName, lastName, gender, age)
# Если пользователя нет, верните None

def getUserInfo(user_id):
    url = f"https://dummyjson.com/users/{user_id}/"
    response = requests.get(url)

    if not response.ok:
        return

    data_dict = response.json()
    user = {
        "firstName": data_dict["firstName"],
        "lastName": data_dict["lastName"],
        "gender": data_dict["gender"],
        "age": data_dict["age"]
    }
    return user

user = getUserInfo(2)
print(user)