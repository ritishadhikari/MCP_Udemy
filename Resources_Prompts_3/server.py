from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.prompts import base

mcp=FastMCP("Recipe-Stateless", stateless_http=True)

_FAKE_DB={
    "chili_con_carne": "Chilli con Carne\n Beans\n Ground Meat\n Chilli\n...",
    "pancakes":"Pancakes\n Flour\n Milk\n Eggs\n"
}

@mcp.resource("recipes://list")
def list_recipes() -> str:
    """
        Returns a Comma separated list of all available recipes
    """
    return ", ".join(sorted(_FAKE_DB))

@mcp.resource("recipes://{dish}")
def get_recipee(dish: str) -> str:
    """
        Returns the recipe for the specified recipe
    """
    return _FAKE_DB.get(dish.lower(),f"No recipee found for {dish}")

@mcp.tool(description="Doubles an integer")
def double(n: int) -> int:
    return n*2

@mcp.prompt()
def review_recipee(recipee: str) -> list[base.Message]:
    return [
        base.UserMessage(content="Please review this recipee"),
        base.UserMessage(content=recipee)
    ]

if __name__=="__main__":
    mcp.run(transport="streamable-http")