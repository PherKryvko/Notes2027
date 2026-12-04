import asyncio 

async def fake_call(index : int, delay : int):
    await asyncio.sleep(delay)
    return index 

async def run_limited(seconds_list: list[float], limit: int) -> list[str]:
    gate = asyncio.Semaphore(limit)

    async def one(i: int, seconds: float) -> str:
        async with gate:
            return await fake_call(str(i), seconds)

    return await asyncio.gather(*(one(i, s) for i, s in enumerate(seconds_list)))