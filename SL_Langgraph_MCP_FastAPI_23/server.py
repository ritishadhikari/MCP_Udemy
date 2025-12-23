from fastmcp import FastMCP

mcp=FastMCP(name="Math Server", stateless_http=True)

@mcp.tool(name="get_addition", description="Returns addition of two numbers")
def add(a:int, b: int) -> str:
    return str(a+b)

@mcp.tool(name="get_subtraction", description="Returns subtraction of two numbers")
def sub(a: int, b: int) -> str:
    return str(a-b)
