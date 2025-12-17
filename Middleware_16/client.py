import asyncio
from fastmcp import Client
from fastmcp.client.transports import StreamableHttpTransport

async def main():
    client=Client(transport=StreamableHttpTransport(url="http://127.0.0.1:8000/mcp/"))
    async with client:
        res=await client.call_tool(name="add",arguments={"a":8,"b":5})
        print(f"Result:{res.content[0].text}")


if __name__=="__main__":
    asyncio.run(main())