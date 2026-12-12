# Создание и выполнение асинхронных функций

# Напишите программу, которая создает и выполняет несколько асинхронных функций,
# каждая из которых использует оператор await для ожидания завершения другой асинхронной функции.

# Напишите тут ваш код

import asyncio


async def async_function_1():
    print("Запуск async_function_1")
    await asyncio.sleep(2)
    print("Завершение async_function_1")


async def async_function_2():
    print("Запуск async_function_2")
    await asyncio.sleep(1)
    print("Завершение async_function_2")


async def main():
    print("Запуск main")
    task1 = asyncio.create_task(async_function_1())
    task2 = asyncio.create_task(async_function_2())

    await task1
    await task2
    print("Завершение main")


asyncio.run(main())


async def main():
    # Использование await для ожидания выполнения асинхронной функции
    name = await print_name()
    age = await print_age()
    print(f"Приветствую тебя, {name}! Хоть тебе уже и {age} лет.")


asyncio.run(main())
