import asyncio
from contextlib import AsyncExitStack
 
async def get_connnection(name):
    class ctx():
        async def __aenter__(self):
            print(f"Enter......{name}")
            return name
        async def __aexit__(self, exc_type, exc_val, exc_tb):
            print(f"Exit.... {name}")
    return ctx()

async def main():
    async with AsyncExitStack() as stack:
        a = await stack.enter_async_context(await get_connnection("A"))
        if a == "A":
          b = await stack.enter_async_context(await get_connnection("B"))
          print(f"Using connections: {a} and {b}")
          await asyncio.sleep(2)
        async def customCleanUp():
            print("Custom clean-up logic here")
            await asyncio.sleep(2)
        stack.push_async_callback(customCleanUp)  
        print(f"Donig work with {a} and maybe {locals().get('b')}")  
        await asyncio.sleep(2)

    

asyncio.run(main())        