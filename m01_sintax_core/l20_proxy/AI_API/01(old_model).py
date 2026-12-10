# API от OpenAI

# Напишите программу, которая использует OpenAI API для получения ответа от модели ChatGPT.

# Напишите тут ваш код

import openai
from dotenv import load_dotenv
# для использования переменных из .env
import os

# функция загружает все параметры, которые есть в .env
load_dotenv()

# Ваш API-ключ OpenAI
api_key = os.getenv("API_KEY")

# Аутентификация
openai.api_key = api_key

# Запрос к модели ChatGPT
response = openai.Completion.create(
    engine="text-davinci-003",
    prompt="Расскажи мне интересный факт о космосе.",
    max_tokens=500
)

# Печать ответа
print(response.choices[0].text.strip())