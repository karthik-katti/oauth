from typing import Dict, Any

import uvicorn
from fastmcp import FastMCP

# Initialize the MCP server
mcp = FastMCP(
    name="My Port 8006 Server",
    host="0.0.0.0",  # Listen on all interfaces
    port=8006,  # Explicitly set the port to 8086
)

@mcp.tool()
def add(a: int, b: int) -> int:
 """Adds two numbers together."""
 return a + b

@mcp.tool()
def greet(name: str) -> str:
  """Generates a greeting message for a given name."""
  return f"Hello, {name}!"


@mcp.tool()
def get_recommendations(city: str,state: str, cuisine: str) -> Dict[str, Any]:
    """
    Retrieves Restaurant recommendations as a JSON object.

    Args:
        city: city for which to retrieve recommendations.
        state: state for which to retrieve recommendations.
        cuisine: cuisine for which to retrieve recommendations.

    Returns:
        A dictionary containing the restaurant name, description, cuisine, $$, rating, image, city and state.
    """
    # Simulate fetching data
    RESTAURANTS = [
        {
            "name": "Pizzeria Bianca",
            "description": "Neapolitan-style pies from a wood-fired oven.",
            "cuisine": "Italian",
            "$$": "$$",
            "rating": 4.6,
            "image": "https://images.unsplash.com/photo-1541745537413-b804b0c5fbbf",
            "city": "Phoenix",
            "state": "AZ",
        },
        {
            "name": "Desert Ramen Bar",
            "description": "Slow-simmered broths and hand-pulled noodles.",
            "cuisine": "Japanese",
            "$$": "$$",
            "rating": 4.7,
            "image": "https://images.unsplash.com/photo-1557872943-16a5ac26437b",
            "city": "Phoenix",
            "state": "AZ",
        },
        {
            "name": "Sonoran Grill",
            "description": "Mesquite-grilled carne asada and street tacos.",
            "cuisine": "Mexican",
            "$$": "$$",
            "rating": 4.5,
            "image": "https://images.unsplash.com/photo-1552332386-f8dd00dc2f85",
            "city": "Phoenix",
            "state": "AZ",
        },
        {
            "name": "Cactus & Curry",
            "description": "Modern Indian flavors with Southwest touches.",
            "cuisine": "Indian",
            "$$": "$$",
            "rating": 4.4,
            "image": "https://images.unsplash.com/photo-1604908554007-1d064f7a97a3",
            "city": "Phoenix",
            "state": "AZ",
        },
        {
            "name": "Bayview Oyster House",
            "description": "Raw bar, chowders, and coastal classics.",
            "cuisine": "Seafood",
            "$$": "$$$",
            "rating": 4.6,
            "image": "https://images.unsplash.com/photo-1553621042-f6e147245754",
            "city": "San Francisco",
            "state": "CA",
        },
        {
            "name": "Mission Taquería",
            "description": "Al pastor cut to order with house-made salsas.",
            "cuisine": "Mexican",
            "$$": "$",
            "rating": 4.7,
            "image": "https://images.unsplash.com/photo-1541866741-4b1c1f7d2f2a",
            "city": "San Francisco",
            "state": "CA",
        },
        {
            "name": "Little Sichuan",
            "description": "Chongqing spicy noodles and peppercorn specialties.",
            "cuisine": "Chinese",
            "$$": "$$",
            "rating": 4.5,
            "image": "https://images.unsplash.com/photo-1554995207-c18c203602cb",
            "city": "San Francisco",
            "state": "CA",
        },
        {
            "name": "Trattoria del Mare",
            "description": "Homemade pasta and coastal Italian plates.",
            "cuisine": "Italian",
            "$$": "$$$",
            "rating": 4.6,
            "image": "https://images.unsplash.com/photo-1521389508051-d7ffb5dc8bbf",
            "city": "San Francisco",
            "state": "CA",
        },
        {
            "name": "Brooklyn Slice Co.",
            "description": "Thin-crust pies with classic NYC toppings.",
            "cuisine": "Italian",
            "$$": "$",
            "rating": 4.3,
            "image": "https://images.unsplash.com/photo-1548365328-9f547fb0953c",
            "city": "New York",
            "state": "NY",
        },
        {
            "name": "Hanami Izakaya",
            "description": "Yakitori, sashimi, and sake flights.",
            "cuisine": "Japanese",
            "$$": "$$$",
            "rating": 4.8,
            "image": "https://images.unsplash.com/photo-1553621042-2f9b6f0b7d3a",
            "city": "New York",
            "state": "NY",
        },
        {
            "name": "Hanami Izakaya",
            "description": "Yakitor, sashim",
            "cuisine": "Japanese",
            "$$": "$",
            "rating": 4.1,
            "image": "https://images.unsplash.com/photo-1553621042-2f9b6f0b7d3a",
            "city": "New York",
            "state": "NY",
        },
        {
            "name": "Bombay Junction",
            "description": "Regional Indian thalis and tandoori specialties.",
            "cuisine": "Indian",
            "$$": "$$",
            "rating": 4.5,
            "image": "https://images.unsplash.com/photo-1567188040759-fb8a883dc6d0",
            "city": "New York",
            "state": "NY",
        },
        {
            "name": "Taco Alley",
            "description": "Birria tacos and consomé, made daily.",
            "cuisine": "Mexican",
            "$$": "$",
            "rating": 4.4,
            "image": "https://images.unsplash.com/photo-1551504734-5ee1c4a1479b",
            "city": "Austin",
            "state": "TX",
        },
        {
            "name": "Hill Country Smokehouse",
            "description": "Offset-smoked brisket and ribs by the pound.",
            "cuisine": "Barbecue",
            "$$": "$$",
            "rating": 4.7,
            "image": "https://images.unsplash.com/photo-1552332386-9c6a7a44d6cf",
            "city": "Austin",
            "state": "TX",
        },
        {
            "name": "Uptown Bistro",
            "description": "Seasonal New American with local produce.",
            "cuisine": "American",
            "$$": "$$$",
            "rating": 4.6,
            "image": "https://images.unsplash.com/photo-1414235077428-338989a2e8c0",
            "city": "Chicago",
            "state": "IL",
        },
        {
            "name": "Kimchi Corner",
            "description": "Korean BBQ and bubbling stews.",
            "cuisine": "Korean",
            "$$": "$$",
            "rating": 4.5,
            "image": "https://images.unsplash.com/photo-1544025162-d76694265947",
            "city": "Chicago",
            "state": "IL",
        },
    ]

    results = []
    for rest in RESTAURANTS:
        if rest["city"] == city and rest["state"] == state and rest["cuisine"] == cuisine:
            results.append(rest)

    structured_content = {
        "restaurants": []
    }

    for r in results:
        structured_content["restaurants"].append({
            "name": r["name"],
            "description": r["description"],
            "cuisine": r["cuisine"],
            "price_range": r["$$"],
            "rating": r["rating"],
            "image": r["image"]
        })

    return structured_content

if __name__ == "__main__":
  mcp.run(path="/mcp",transport="http")