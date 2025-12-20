import asyncio
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client


SERVER="http://127.0.0.1:8000/mcp/"


async def main() -> None:
    async with streamable_http_client(SERVER) as (read, write,_):
        async with ClientSession(read, write) as session:
            resources=await session.list_resources()
            print(f"Resources:{[r.uri for r in resources.resources]}")

            tools=await session.list_tools()
            print(f"Tools:{[t.name for t in tools.tools]}")

            prompts=await session.list_prompts()
            print(f"Prompts:{[p.name for p in prompts.prompts]}")

            recipe_response=await session.read_resource("recipes://chili_con_carne")
            recipe_text=recipe_response.contents[0].text 
            print(f"Recipe:\n {recipe_text}")

            doubled_response=await session.call_tool("double",{"n":21})
            doubled_value=doubled_response.content[0].text
            print(f"\n21 doubled -> {doubled_value}")

            prompt_response=await session.get_prompt(
                "review_recipee",
                {'recipee': recipe_text }
            )

            print("\nPrompt Messages")
            for message in prompt_response.messages:
                print(f"[{message.role}] {message.content.text}")


            
if __name__=="__main__":    
    asyncio.run(main())



