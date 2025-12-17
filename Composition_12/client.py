import asyncio

from fastmcp import Client
from fastmcp.client.transports import StreamableHttpTransport

async def main():
    transport=StreamableHttpTransport(url="http://127.0.0.1:8000/mcp/")
    client=Client(transport=transport)
    
    async with client:
        tools=await client.list_tools()
        print("=========Available Tools=========")
        for tool in tools:
            print(f"Tool Name: {tool.name}")

        print()

        result_add=await client.call_tool(name="add_add", arguments={"a":8,"b":21})
        print(result_add.content[0].text)
        
        result_subtract=await client.call_tool(name="subtract_subtract", arguments={"a":8,"b":21})
        print(result_subtract.content[0].text)


if __name__=="__main__":
    asyncio.run(main=main())