from server import mcp
from fastapi import FastAPI
import uvicorn

mcp_app=mcp.http_app("/mcp_app")

app=FastAPI(title="MCP Math Service", lifespan=mcp_app.lifespan)

app.mount(path="/mcp",app=mcp_app)

if __name__=="__main__":
    uvicorn.run(app=app, host="127.0.0.1",port=8000)