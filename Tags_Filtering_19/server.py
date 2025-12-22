from fastmcp import FastMCP
from fastmcp.server.middleware import Middleware, MiddlewareContext


mcp=FastMCP(name="TagFilterDemo")

class TagFilteringMiddleware(Middleware):
    async def on_list_tools(self,context :MiddlewareContext, call_next):
        tools=await call_next(context)
        qp=context.fastmcp_context.request_context.request.query_params
        q=qp.get('tags')
        if not q:
            return tools
        tags={t.strip() for t in q.split(",") if t.strip()}
        return [t for t in tools if tags & t.tags]
    
mcp.add_middleware(TagFilteringMiddleware())
@mcp.tool(tags={'math'})
def add(a: int, b: int) -> int:
    return a+b

@mcp.tool(tags={'search'})
def search(item: str):
    db1={
        'a':'apple',
        'b':'ball',
        'c':'cat'
    }

if __name__=="__main__":
    mcp.run(transport="streamable-http",host="127.0.0.1")

