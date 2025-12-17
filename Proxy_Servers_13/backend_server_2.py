from fastmcp import FastMCP

legacy_backend_mcp=FastMCP(name="LegacySSEBackendAdd")

@legacy_backend_mcp.tool(description="Subtract two integers")
def subtract(a:int, b: int) -> int:
    print(f"[LegacySSEBackendAdd] subtract a={a} b={b}")
    return a-b

if __name__=="__main__":
    print("Starting LegacySSEBackendSubtract (SSE) on port 9002")
    legacy_backend_mcp.run(transport="sse", host="127.0.0.1", port=9002)