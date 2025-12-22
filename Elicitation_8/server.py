from fastmcp import FastMCP, Context
from fastmcp.server.elicitation import AcceptedElicitation

mcp=FastMCP(name="Elicitation Server")

@mcp.tool(description="Add two integers after explicit confirmation")
async def add_with_confirmation(a: int, b: int, ctx: Context) -> int:
    MESSAGE=f"Type yes to add {a} and {b}"
    resp=await ctx.elicit(message=MESSAGE, response_type=str)
    if isinstance(resp, AcceptedElicitation):
        await ctx.info(message="Confirmed by User")
        return a+b
    else:
        await ctx.info(message="Declined by user")
        return 0

if __name__=="__main__":
    mcp.run(transport="streamable-http", host="127.0.0.1")