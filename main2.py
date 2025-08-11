import asyncio
 
async def get_connnection(name):
    class ctx():
        async def __aenter__(self):
            print(f"Enter...{name}")
            return name
        async def __aexit__(self, exc_type, exc_val, exc_tb):
            print(f"Exit {name}")
    return ctx()

async def main():
    async with await get_connnection("A") as a:
        async with await get_connnection("B") as b:
            print(F"Using connections: {a} and {b}")
        print(f"Using connection: {a}")        

asyncio.run(main())        