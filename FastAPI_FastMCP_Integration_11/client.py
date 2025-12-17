import asyncio
from fastmcp import Client
from fastmcp.client.transports import StreamableHttpTransport


async def main():
    transport=StreamableHttpTransport(url="http://127.0.0.1:8000/mcpserver/mcp")
    client=Client(transport=transport)
    async with client:
        result=await client.call_tool(
            name="add",
            arguments={"a":5,"b":6}
            )
        print(f"5+6={result.content[0].text}")
        

if __name__=="__main__":
    asyncio.run(main=main())