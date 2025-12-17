from fastmcp import FastMCP

mcp=FastMCP(name="DeclarativeJSONDemo")

@mcp.tool(description="Add two Integers")
def add(a:int, b: int) -> int:
    return a+b

# need to run with uv run fastmcp run fastmcp.json