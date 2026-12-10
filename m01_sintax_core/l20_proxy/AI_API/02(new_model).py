from openai import OpenAI, OpenAIError

MODEL = "gpt-5.4-mini"

def get_openai_response(api_key, prompt):
    client = OpenAI(api_key=api_key)
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content.strip()

api_key = input("Введите ваш API-ключ OpenAI: ")
prompt = input("Введите ваш запрос для модели ChatGPT: ")
try:
    response = get_openai_response(api_key, prompt)
    print("Ответ от модели ChatGPT:")
    print(response)
except OpenAIError as error:
    print(f"Не удалось получить ответ от OpenAI API: {error}")
