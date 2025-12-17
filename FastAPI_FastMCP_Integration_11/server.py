from fastmcp import FastMCP

mcp=FastMCP(name="AddServer", stateless_http=True)

@mcp.tool(description="Add two integers")
def add(a:int, b: int) -> int:
    return a+b
