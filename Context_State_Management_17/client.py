import asyncio
from fastmcp import Client
from fastmcp.client.transports import StreamableHttpTransport

async def main():
    client=Client(StreamableHttpTransport(url="http://127.0.0.1:8000/mcp/"))
    async with client:
        tools=await client.list_tools()
        print(f"TOOLS: {[t.name for t in tools]}")

        r1=await client.call_tool(name="create_note", arguments={"text":"hello"})
        print(f"CREATE:{r1.content[0].text}")

        r2=await client.call_tool(name="get_note")
        print(f"CREATE: {r2.content[0].text}")

if __name__=="__main__":
    asyncio.run(main())