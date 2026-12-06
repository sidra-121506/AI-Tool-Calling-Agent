
import json
from pathlib import Path


def get_product_price(product_name: str) -> dict:
    """Find a product in product.json and return its price."""

    file_path = Path(__file__).parent / "product.json"

    with open(file_path, "r", encoding="utf-8") as file:
        products = json.load(file)

    matches = [
        product for product in products
        if product_name.lower() in product["name"].lower()
    ]

    print("\nTool Called: get_product_price")

    if not matches:
        return {"error": f"Product '{product_name}' not found."}

    if len(matches) > 1:
        return {
            "message": "Multiple products found. Please specify the full name.",
            "products": [p["name"] for p in matches]
        }

    product = matches[0]

    return {
        "name": product["name"],
        "price": product["price"],
        "currency": "PKR"
    }
