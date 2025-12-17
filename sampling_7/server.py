from fastmcp import Context, FastMCP
mcp=FastMCP(name="DocGenServer")

@mcp.tool(
    name="generate_docstring",
    description="Generate a Python docstring for a given function code snippet"
)
async def generate_docstring(code:str, ctx: Context) -> str:
    print("Server Tool `generate_docstring` called")
    print(f"Server Input Code :\n{code}")

    systemPrompt="You are a Python Documentation Assistant"
    prompt=(
        f"""
        Given the following Python function code, write a concise PEP-257 compliant
        docstring. Your answer should include only the tripple-quoted docstring \n\n
        {code}
        """
    )
    print(f"Sampling prompt constructed: {prompt}")

    response=await ctx.sample(
        messages=prompt,
        system_prompt=systemPrompt,
        temperature=0.8,
        max_tokens=150
    )

    result=response.text.strip()
    print(f"Server Returning Docstring: {result}")
    return result

if __name__=="__main__":
    mcp.run(transport="streamable-http", host="127.0.0.1")