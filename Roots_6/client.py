import asyncio
import os

from fastmcp import Client
from fastmcp.client.transports import StreamableHttpTransport 

async def main():
    script_dir=os.path.dirname(os.path.abspath(__file__))
    demo_root=os.path.join(script_dir, "demo_root")
    project_root=os.path.join(script_dir, "project_root")

    transport=StreamableHttpTransport(url="http://127.0.0.1:8000/mcp/")
    roots=[
        f"file://{project_root}",
        # f"file://{docs_root}",
    ]   

    client=Client(transport=transport, roots=roots)

    async with client:
        result=await client.call_tool("find_file",{"filename":"helper.py"})
        print("Found Paths")
        if not result.content:
            print("No Matches")
        for r in result.content:
            print(r.text)

if __name__=="__main__":
    asyncio.run(main())