import asyncio
from contextlib import asynccontextmanager

@asynccontextmanager
async def make_connection(name):
    print("conecting...{name}")
    yield name
    print("Connected!{name}")

async def main():
    async with make_connection("A") as a: 
        print(f"Using connection: {a}")
        await asyncio.sleep(1)
    print("Done the connection")   

asyncio.run(main())    