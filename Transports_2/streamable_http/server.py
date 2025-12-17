from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Demo Server", stateless_http=True)


@mcp.tool(description="Add two integers")
def add(a: int, b: int) -> int:
    return a + b


if __name__ == "__main__":
    # stdio: only for testing, streamable-http: for real use
    # SSE (Server-Sent Events) Server push live updates to the clients (EventStream) and client communicates back via HTTP Post (now depracated)
    mcp.run(transport="streamable-http")  