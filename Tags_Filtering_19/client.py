import asyncio
from fastmcp import Client
from fastmcp.client.transports import StreamableHttpTransport


async def main():
    c1=Client(transport=StreamableHttpTransport(
        url="http://localhost:8000/mcp/?tags=math"
        ))
    async with c1:
        tools=await c1.list_tools()
        print("http://localhost:8000/mcp/?tags=math")
        print(f"Count:{len(tools)}")
        for t in tools:
            print(t.name)
    
    c2=Client(transport=StreamableHttpTransport(
        url="http://localhost:8000/mcp/?tags=search"
        ))
    async with c2:
        tools=await c2.list_tools()
        print("http://localhost:8000/mcp/?tags=search")
        print(f"Count:{len(tools)}")
        for t in tools:
            print(t.name)

if __name__=="__main__":
    asyncio.run(main=main())  