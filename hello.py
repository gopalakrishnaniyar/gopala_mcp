import asyncio
print("Hello World")

def normal():
    return "normal"

async def fancy():
    #await asyncio.sleep(1)
    return "fancy"

print("normal() =>",normal())
print("fancy() =>",asyncio.run(fancy()))