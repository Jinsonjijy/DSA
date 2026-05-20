import asyncio

async def work():
    print("starting sleeping")
    asyncio.sleep(1)
    print("ending sleeping")

async def main():
    tasks = [asyncio.create_task(work()) for _ in range(3)]
    await asyncio.wait(tasks)

asyncio.run(main())