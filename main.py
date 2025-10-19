# main.py
"""
Simple MCP Server Example
--------------------------
This server provides:
1. Four basic math tools:
   - add_numbers(a, b)
   - subtract_numbers(a, b)
   - multiply_numbers(a, b)
   - divide_numbers(a, b)
2. One resource:
   - get_multiplication_tables() -> Tables of 2 to 20
"""

from fastmcp import FastMCP

# Create the MCP server instance
mcp = FastMCP("simple-math-server")

# ----------------------------
# 🧮 TOOL 1: Addition
# ----------------------------
@mcp.tool()
def add_numbers(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


# ----------------------------
# ➖ TOOL 2: Subtraction
# ----------------------------
@mcp.tool()
def subtract_numbers(a: float, b: float) -> float:
    """Subtract two numbers."""
    return a - b


# ----------------------------
# ✖️ TOOL 3: Multiplication
# ----------------------------
@mcp.tool()
def multiply_numbers(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b


# ----------------------------
# ➗ TOOL 4: Division
# ----------------------------
@mcp.tool()
def divide_numbers(a: float, b: float) -> float:
    """Divide two numbers. Handles divide-by-zero gracefully."""
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b


# ----------------------------
# 📘 RESOURCE: Multiplication Tables (2–20)
# ----------------------------
@mcp.resource("info://server")
def get_multiplication_tables() -> dict:
    """
    Return multiplication tables for numbers 2 to 20.
    Example: {2: [2, 4, 6, ...], 3: [3, 6, 9, ...], ...}
    """
    tables = {}
    for num in range(2, 21):
        tables[num] = [num * i for i in range(1, 11)]
    return tables


# ----------------------------
# 🚀 Run Server
# ----------------------------
if __name__ == "__main__":
    # Run server via stdio (Claude Desktop compatible)
    mcp.run(transport="http", host="0.0.0.0", port=8000)
