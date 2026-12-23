import sys
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Math")


@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers."""
    print(f"Math tool: adding {a} + {b}", file=sys.stderr)
    return a + b


@mcp.tool()
def multiply(a: int, b: int) -> int:
    """Multiply two numbers."""
    print(f"Math tool: multiplying {a} * {b}", file=sys.stderr)
    return a * b


if __name__ == "__main__":
    # Keep stdout reserved for the MCP stdio protocol.
    mcp.run(transport="stdio")
