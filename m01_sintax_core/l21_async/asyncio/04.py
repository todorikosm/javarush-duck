# Выполнение нескольких задач параллельно

# Напишите программу, которая использует asyncio.gather() для выполнения нескольких асинхронных задач параллельно
# и собирает их результаты.

# Напишите тут ваш код

import asyncio

async def task2(dalay, text):
    await asyncio.sleep(dalay)
    return text

async def task1():
    result = await asyncio.gather(
        task2(1, "hello"),
        task2(2, "world")
    )
    print(result)

asyncio.run(task1())