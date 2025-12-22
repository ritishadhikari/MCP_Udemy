from fastmcp import FastMCP

mcp=FastMCP(name="get_addition", stateless_http=True)

@mcp.tool(
    name="get_addition",
    description="Returns addition of two numbers"
)
def add(a:int, b:int) -> str:
    """
    Args:
        a(int): The first of the two numbers to be added
        b(int): The second of the two numbers to be added
    Returns:
        int: The addition of those two numbers
    """
    print(f"Value of a: {a}, Value of b: {b}")
    return str(a+b)

if __name__=="__main__":
    mcp.run(transport="streamable-http", 
            host="127.0.0.1", 
            port=3100)