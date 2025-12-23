from fastmcp import FastMCP

mcp=FastMCP(name="get_addition", stateless_http=True)

@mcp.tool(
    name="get_subtraction",
    description="Returns subtraction of two numbers"
)
def sub(a:int, b:int) -> str:
    """
    Args:
        a(int): The first of the two numbers to be subtracted from
        b(int): The second of the two numbers to be subtracted to
    Returns:
        int: The addition of those two numbers
    """
    print(f"Value of a: {a}, Value of b: {b}")
    return str(a-b)

if __name__=="__main__":
    mcp.run(transport="streamable-http", 
            host="127.0.0.1", 
            port=3200)