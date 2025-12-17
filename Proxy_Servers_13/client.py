import asyncio
from fastmcp import Client
from fastmcp.client.transports import StreamableHttpTransport

PROXY_URL="http://127.0.0.1:8000/mcp/"

async def main():
    print(f"Connecting to proxy at {PROXY_URL}")
    client=Client(transport=StreamableHttpTransport(url=PROXY_URL))

    async with client:
        print("Calling add")
        res_add=await client.call_tool(name="add_add",arguments={"a":7, "b":5})
        if res_add:
            print(f"Add response: {res_add.content[0].text}")

        print("Calling subtract")
        res_subtract=await client.call_tool(name="subtract_subtract",arguments={"a":7, "b":5})
        if res_subtract:
            print(f"Subtract response: {res_subtract.content[0].text}")

if __name__=="__main__":
    asyncio.run(main=main())