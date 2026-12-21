import os
import sys
import json
import logging
from mcp.server.fastmcp import FastMCP

# Configure logging to stderr (required for MCP STDIO mode)
logging.basicConfig(level=logging.ERROR, stream=sys.stderr)

# Initialize MCP Server
mcp = FastMCP("InventoryManagementSystem")

# Store JSON file in the exact same folder as this script
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "inventory_data.json")

# Default starter data if JSON file does not exist yet
DEFAULT_INVENTORY = [
    {"id": "P101", "name": "Wireless Mouse", "price": 25.0, "quantity": 15},
    {"id": "P102", "name": "Mechanical Keyboard", "price": 75.0, "quantity": 3},
]


# --- JSON Persistence Functions ---
def load_inventory() -> list:
    """Load inventory list from JSON file, or create it with default items."""
    if not os.path.exists(DATA_FILE):
        save_inventory(DEFAULT_INVENTORY)
        return list(DEFAULT_INVENTORY)
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return list(DEFAULT_INVENTORY)


def save_inventory(data: list) -> None:
    """Save the current inventory list to the JSON file."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


# Load initial inventory into memory
inventory = load_inventory()


# --- Core Shared Helper Functions ---
def find_product(product_id: str):
    """Find a product dictionary in the inventory list by ID."""
    for item in inventory:
        if item["id"].lower() == product_id.strip().lower():
            return item
    return None


def create_product_logic(product_id: str, name: str, price: float, quantity: int):
    if not product_id.strip() or not name.strip():
        raise ValueError("Product ID and Name cannot be empty.")
    if price < 0:
        raise ValueError("Price cannot be negative.")
    if quantity < 0:
        raise ValueError("Quantity cannot be negative.")
    if find_product(product_id) is not None:
        raise ValueError(f"Product ID '{product_id}' already exists.")

    new_product = {
        "id": product_id.strip(),
        "name": name.strip(),
        "price": round(float(price), 2),
        "quantity": int(quantity),
    }
    inventory.append(new_product)
    save_inventory(inventory)
    return new_product


def update_quantity_logic(product_id: str, new_quantity: int):
    if new_quantity < 0:
        raise ValueError("Quantity cannot be negative.")
    item = find_product(product_id)
    if item is None:
        raise KeyError(f"Product ID '{product_id}' not found.")
    old_qty = item["quantity"]
    item["quantity"] = int(new_quantity)
    save_inventory(inventory)
    return item, old_qty


def delete_product_logic(product_id: str):
    item = find_product(product_id)
    if item is None:
        raise KeyError(f"Product ID '{product_id}' not found.")
    inventory.remove(item)
    save_inventory(inventory)
    return item


def low_stock_logic():
    return [item for item in inventory if item["quantity"] < 5]


# =========================================================
# MCP TOOLS (For Claude Desktop / AI Clients)
# =========================================================

@mcp.tool()
def add_product(product_id: str, name: str, price: float, quantity: int) -> str:
    """Add a new product to the inventory and save to JSON."""
    try:
        item = create_product_logic(product_id, name, price, quantity)
        return f"Success: Added '{item['name']}' (ID: {item['id']}) with quantity {item['quantity']}."
    except ValueError as e:
        return f"Error: {e}"


@mcp.tool()
def view_all_products() -> str:
    """Display all products currently in the inventory."""
    if not inventory:
        return "Inventory is currently empty."
    lines = ["--- Current Inventory ---"]
    for item in inventory:
        lines.append(
            f"ID: {item['id']} | Name: {item['name']} | "
            f"Price: ${item['price']:.2f} | Qty: {item['quantity']}"
        )
    return "\n".join(lines)


@mcp.tool()
def search_product_by_id(product_id: str) -> str:
    """Search for a specific product using its Product ID."""
    item = find_product(product_id)
    if item is None:
        return f"Not Found: No product found with ID '{product_id}'."
    return (
        f"Product Found -> ID: {item['id']}, Name: {item['name']}, "
        f"Price: ${item['price']:.2f}, Quantity: {item['quantity']}"
    )


@mcp.tool()
def update_product_quantity(product_id: str, new_quantity: int) -> str:
    """Update the stock quantity of an existing product and save to JSON."""
    try:
        item, old_qty = update_quantity_logic(product_id, new_quantity)
        return (
            f"Success: Updated '{item['name']}' (ID: {item['id']}) "
            f"quantity from {old_qty} to {item['quantity']}."
        )
    except (ValueError, KeyError) as e:
        return f"Error: {e}"


@mcp.tool()
def delete_product(product_id: str) -> str:
    """Delete a product from the inventory by its ID and save to JSON."""
    try:
        item = delete_product_logic(product_id)
        return f"Success: Deleted '{item['name']}' (ID: {item['id']}) from inventory."
    except KeyError as e:
        return f"Error: {e}"


@mcp.tool()
def get_low_stock_products() -> str:
    """Display all products with stock quantity below 5."""
    low_stock = low_stock_logic()
    if not low_stock:
        return "All products have sufficient stock (5 or more)."
    lines = ["--- Low Stock Alert (Qty < 5) ---"]
    for item in low_stock:
        lines.append(
            f"ID: {item['id']} | Name: {item['name']} | Remaining Qty: {item['quantity']}"
        )
    return "\n".join(lines)


# --- Entry Point ---
if __name__ == "__main__":
    mcp.run(transport="stdio")
