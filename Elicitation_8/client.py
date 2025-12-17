import asyncio
from fastmcp import Client
from fastmcp.client.elicitation import ElicitRequestParams, ElicitResult
from fastmcp.client.transports import StreamableHttpTransport


async def elicitation_handler(message: str, response_type: type | None, params: ElicitRequestParams, context):
    print(f"\nServer:  {message}")
    ans=input("Answer (Type 'yes' or 'no')").strip().lower()
    if ans=="yes":
        return ElicitResult(action="accept", content={"value":"yes"})  # will be an instance of AcceptedElicitation 
    else:
        return ElicitResult(action="decline")

async def main():
    client=Client(
        transport=StreamableHttpTransport(url="http://127.0.0.1:8000/mcp/"),
        elicitation_handler=elicitation_handler
        )
    async with client:
        res=await client.call_tool(name="add_with_confirmation", arguments={"a":10,"b":5})
        print(f"Result:{res.data}")


if __name__=="__main__":
    asyncio.run(main=main())