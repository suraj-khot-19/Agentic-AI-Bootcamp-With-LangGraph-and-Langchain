from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Weather")


@mcp.tool()
async def get_weather(city: str) -> str:
    """Return a demo weather report for a city."""
    print(f"Weather tool called for: {city}")
    return f"The demo weather in {city} is rainy."


if __name__ == "__main__":
    # Start this file separately before running main.py.
    mcp.run(transport="streamable-http")
