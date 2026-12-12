import asyncio
import aiohttp
from anyio import gather


async def fetch_post(session, post_id):
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"

    async with session.get(url) as response:
        data = await response.json()
        print(f"Пост {post_id}", data["title"][:30])
        return data


async def main():
    async with aiohttp.ClientSession() as session:
        tasks = []

        for post_id in range(1, 11):
            task = asyncio.create_task(         # или более короткая запись
                fetch_post(session, post_id)    # tasks.append(fetch_post(session, post_id))
            )
            tasks.append(task)

        results = await asyncio.gather(*tasks)

        print(f"Полученные посты: {results}")


asyncio.run(main())
