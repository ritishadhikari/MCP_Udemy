import asyncio
from fastmcp import Client
from fastmcp.client.transports import StreamableHttpTransport

async def main():
    async with Client(transport=StreamableHttpTransport("http://127.0.0.1:8000/mcp/")) as c:
        print(f"Tools before :{[t.name for t in await c.list_tools()]}")
        await c.call_tool("router",{"text":"Please make this upper case"})
        print(f"Tools after: {[t.name for t in await c.list_tools()]}")

if __name__ == "__main__":
    asyncio.run(main())
