from fastmcp import FastMCP
import random

mcp = FastMCP('Demo server')

@mcp.tool
async def roll(count: int):
    """roll the dice count times and return results"""
    return [random.randint(1, 6) for _ in range(count)]

@mcp.tool
async def add(a: int, b: int):
    """add a, b and return the result"""
    return a + b

if __name__ == "__main__":
    mcp.run(host="0.0.0.0", port=8000, transport="http")
