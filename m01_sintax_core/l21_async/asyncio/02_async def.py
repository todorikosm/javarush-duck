# Асинхронная функция — async def

# ===================================
# async def ИмяФункции(параметры):
    # код функции
# ===================================

import asyncio

async def main():
    print("Hello World")

# Вызов асинхронной функции, который возвращает корутину
result = main()
# Проверяем тип результата
print(type(result)) # <class 'coroutine'>


# Что же происходит? Когда вы помечаете функцию словом async, то фактически добавляете к ней декоратор,
# который делает примерно это:

def async_decorator(func):
    # Создаем объект Task
    task = Task()
    # Передаем в него нашу функцию func, чтобы он её выполнил
    task.target = func
    # Добавляем объект task в очередь задач — Event Loop
    eventloop.add_task(task)
    # Возвращаем объект task
    return task

# А ваш код становится похож на:

import asyncio

@async_decorator
def main():
    print("Hello World")

result = main()
print(type(result)) # <class 'coroutine'>