
import requests
from datetime import datetime
from backend.recipes.models import Ingredient
from backend.groceries.models import GroceryPrice
import os

BLS_API_KEY = os.getenv("BLS_API_KEY")
BLS_API_URL = "https://api.bls.gov/publicAPI/v2/timeseries/data/"


# Grocery items supported by BLS

GROCERY_PRICE_SERIES = {
    "eggs": {
        "id": "APU0000708111",
        "unit": "dozen",
    },
    "milk": {
        "id": "APU0000709112",
        "unit": "gallon",
    },
    "chicken": {
        "id": "APU0000706111",
        "unit": "lb",
    },
    "chicken breast": {
        "id": "APU0000FF1101",
        "unit": "lb",
    },
    "ground beef": {
        "id": "APU0000703112",
        "unit": "lb",
    },
    "bananas": {
        "id": "APU0000711211",
        "unit": "lb",
    },
    "bread": {
        "id": "APU0000702111",
        "unit": "lb",
    },
    "flour": {
        "id": "APU0000701111",
        "unit": "lb",
    },
    "rice": {
        "id": "APU0000701312",
        "unit": "lb",
    },
    "pasta": {
        "id": "APU0000701322",
        "unit": "lb",
    },
    "cheddar cheese": {
        "id": "APU0000710212",
        "unit": "lb",
    },
    "american cheese": {
        "id": "APU0000710211",
        "unit": "lb",
    },
    "potatoes": {
        "id": "APU0000712112",
        "unit": "lb",
    },
    "tomatoes": {
        "id": "APU0000712311",
        "unit": "lb",
    },
    "oranges": {
        "id": "APU0000711311",
        "unit": "lb",
    },
}



def get_grocery_price(ingredient_name):
    ingredient_name = ingredient_name.lower().strip()
    item = GROCERY_PRICE_SERIES.get(ingredient_name)

    if not item:
        return None

    api_key = os.environ.get("BLS_API_KEY")

    if not api_key:
        raise ValueError("BLS_API_KEY environment variable is missing.")

    current_year = datetime.now().year

    payload = {
        "seriesid": [item["id"]],
        "startyear": str(current_year - 2),
        "endyear": str(current_year),
        "registrationkey": api_key,
    }

    response = requests.post(
        BLS_API_URL,
        json=payload,
        timeout=20,
    )

    response.raise_for_status()
    data = response.json()

    if data.get("status") != "REQUEST_SUCCEEDED":
        raise ValueError(f"BLS API error: {data.get('message')}")

    results = data.get("Results", [])

    if isinstance(results, list):
        series_list = results[0].get("series", []) if results else []
    else:
        series_list = results.get("series", [])

    if not series_list or not series_list[0].get("data"):
        return None

    latest_data = series_list[0]["data"][0]

    return {
        "ingredient": ingredient_name,
        "price": float(latest_data["value"]),
        "price_unit": item["unit"],
        "year": latest_data["year"],
        "period": latest_data["period"],
    }


def save_grocery_price(ingredient_name):
    price_data = get_grocery_price(ingredient_name)

    if not price_data:
        return None

    ingredient, created = Ingredient.objects.get_or_create(
        name=ingredient_name
    )

    grocery_price, created = GroceryPrice.objects.update_or_create(
        ingredient=ingredient,
        defaults={
            "average_price": price_data["price"],
            "price_unit": price_data["price_unit"],
        }
    )

    return grocery_price

def save_recipe_ingredients(recipe_ingredients):
    saved_ingredients = []

    for item in recipe_ingredients:
        ingredient_name = item.get("name", "").strip()

        if not ingredient_name:
            continue

        ingredient, created = Ingredient.objects.get_or_create(
            name=ingredient_name
        )

        saved_ingredients.append(ingredient)

    return saved_ingredients