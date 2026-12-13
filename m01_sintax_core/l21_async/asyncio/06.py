# Метод sleep()

# Напишите асинхронную функцию, которая принимает строку и задержку в секундах, затем выводит строку после указанной задержки.
# Создайте две задачи, каждая из которых вызывает эту функцию с разными строками и задержками.
# Запустите их одновременно, используя метод asyncio.run().

# Напишите тут ваш код

import asyncio


async def say(text, delay):
    await asyncio.sleep(delay)
    print(text)


async def main():
    result = await asyncio.gather(
        say("hello", 1),
        say("world", 2)
    )


asyncio.run(main())
