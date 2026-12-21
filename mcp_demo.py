# Import required libraries
import logging
import sys
from mcp.server.fastmcp import FastMCP

# Configure logging
# Logs must go to stderr, not stdout
logging.basicConfig(
    level=logging.ERROR,
    stream=sys.stderr
)

# Create MCP server
mcp = FastMCP("Simple Calculator & Unit Converter")

# --- Calculator Tools ---

# Tool 1: Addition
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

# Tool 2: Multiplication
@mcp.tool()
def multiply(a: int, b: int) -> int:
    """Multiply two numbers"""
    return a * b

# Tool 3: Subtraction
@mcp.tool()
def subtract(a: int, b: int) -> int:
    """Subtract two numbers"""
    return a - b

# --- Unit Converter Tools ---

# Tool 4: Kilometers to Miles
@mcp.tool()
def km_to_miles(km: float) -> float:
    """Convert kilometers to miles."""
    return round(km * 0.621371, 2)

# Tool 5: Miles to Kilometers
@mcp.tool()
def miles_to_km(miles: float) -> float:
    """Convert miles to kilometers."""
    return round(miles * 1.60934, 2)

# Tool 6: Celsius to Fahrenheit
@mcp.tool()
def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert Celsius to Fahrenheit."""
    return round((celsius * 9 / 5) + 32, 2)

# Tool 7: Fahrenheit to Celsius
@mcp.tool()
def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """Convert Fahrenheit to Celsius."""
    return round((fahrenheit - 32) * 5 / 9, 2)

# Tool 8: Kilograms to Pounds
@mcp.tool()
def kg_to_pounds(kg: float) -> float:
    """Convert kilograms to pounds."""
    return round(kg * 2.20462, 2)

# Tool 9: Pounds to Kilograms
@mcp.tool()
def pounds_to_kg(pounds: float) -> float:
    """Convert pounds to kilograms."""
    return round(pounds * 0.453592, 2)

# Tool 10: Centimeters to Inches
@mcp.tool()
def cm_to_inches(cm: float) -> float:
    """Convert centimeters to inches."""
    return round(cm * 0.393701, 2)

# Tool 11: Inches to Centimeters
@mcp.tool()
def inches_to_cm(inches: float) -> float:
    """Convert inches to centimeters."""
    return round(inches * 2.54, 2)

# Tool 12: Liters to Gallons
@mcp.tool()
def liters_to_gallons(liters: float) -> float:
    """Convert liters to US gallons."""
    return round(liters * 0.264172, 2)

# Tool 13: Gigabytes to Megabytes
@mcp.tool()
def gb_to_mb(gb: float) -> float:
    """Convert gigabytes (GB) to megabytes (MB)."""
    return round(gb * 1024, 2)

# Start MCP server using STDIO
if __name__ == "__main__":
    mcp.run(transport="stdio")
