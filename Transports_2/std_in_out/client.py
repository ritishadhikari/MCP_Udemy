# No need to run this file separately, it is run by the server.py file in the same directory.

import asyncio
import sys

from mcp import ClientSession
from mcp.client.stdio import StdioServerParameters, stdio_client


async def main() -> None:
     server_params=StdioServerParameters(
          command=sys.executable,
          args=["server.py"],
          env=None
     )

     async with stdio_client(server_params) as (read, write):
          async with ClientSession(read, write) as session:
               await session.initialize()
               res=await session.call_tool("add",{"a":10,"b":25})
               print(f"10+25={res.content[0].text}")

if __name__ == "__main__":
     asyncio.run(main())