import requests


def search_recipes(name):
    response = requests.get(
        "https://www.themealdb.com/api/json/v1/1/search.php",
        params={"s": name},
        timeout=15,
    )
    response.raise_for_status()
    return response.json().get("meals") or []
def search_recipes_by_ingredient(ingredient):
    response = requests.get(
        "https://www.themealdb.com/api/json/v1/1/filter.php",
        params={"i": ingredient},
        timeout=15,
    )
    response.raise_for_status()
    return response.json().get("meals") or []
def get_recipe_by_id(recipe_id):
    response = requests.get(
        "https://www.themealdb.com/api/json/v1/1/lookup.php",
        params={"i": recipe_id},
        timeout=15,
    )
    response.raise_for_status()

    recipes = response.json().get("meals") or []
    return recipes[0] if recipes else None
def format_recipe(recipe):
    ingredients = []

    for number in range(1, 21):
        ingredient = (recipe.get(f"strIngredient{number}") or "").strip()
        measure = (recipe.get(f"strMeasure{number}") or "").strip()

        if ingredient:
            ingredients.append({
                "name": ingredient,
                "measure": measure,
            })

    return {
        "id": recipe.get("idMeal"),
        "name": recipe.get("strMeal"),
        "category": recipe.get("strCategory"),
        "area": recipe.get("strArea"),
        "image": recipe.get("strMealThumb"),
        "instructions": recipe.get("strInstructions"),
        "ingredients": ingredients,
    }


def recipe_matches_preferences(recipe, preferences):

    ingredients = []

    for number in range(1, 21):
        ingredient = (recipe.get(f"strIngredient{number}") or "").strip()
        if ingredient:
            ingredients.append(ingredient.lower())

    ingredient_text = " ".join(ingredients)

    def contains_any(words):
        import re
        return any(
            re.search(r"\b" + re.escape(word) + r"\b", ingredient_text)
            for word in words
        )

    meat_and_seafood = [
        "beef", "chicken", "pork", "lamb", "turkey", "duck",
        "bacon", "ham", "sausage", "pepperoni", "veal",
        "venison", "goat", "fish", "salmon", "tuna", "shrimp",
        "prawn", "crab", "lobster", "mussel", "oyster", "clam",
        "anchovy", "sardine", "cod", "tilapia", "mackerel",
        "squid", "octopus", "scallop", "steak", "chuck", "carne", 
        "mutton", "meatball", "caviar"
    ]

    animal_products = [
        "milk", "butter", "cheese", "cream", "yogurt", "yoghurt",
        "egg", "honey", "gelatin", "gelatine", "whey", "casein",
        "ghee", "casein", "lactose", "yogurt", "rennet", "lard", 
        "tallow", "bone broth", "honey"
    ]

    gluten = [
        "wheat", "barley", "rye", "flour", "breadcrumbs",
        "couscous", "bulgur", "semolina", "spelt", "farro",
        "yeast", "malt", "einkorn", "kamut", "graham", "matzo",
        "dinkel", "triticale", "durum", "farina", "toast", 
        "crackers", "bun", "tortilla"
    ]

    dairy = [
        "milk", "butter", "cheese", "cream", "yogurt", "yoghurt",
        "whey", "casein", "ghee"
    ]

    nuts = [
        "peanut", "almond", "cashew", "walnut", "pecan",
        "pistachio", "hazelnut", "macadamia", "pine nut",
        "brazil nut", 
    ]

    if "vegan" in preferences:
        if contains_any(meat_and_seafood + animal_products):
            return False

    elif "vegetarian" in preferences:
        if contains_any(meat_and_seafood):
            return False

    elif "pescatarian" in preferences:
        meat_only = [
            "beef", "chicken", "pork", "lamb", "turkey",
            "duck", "bacon", "ham", "sausage", "pepperoni",
            "veal", "venison", "goat"
        ]
        if contains_any(meat_only):
            return False

    if "gluten-free" in preferences:
        if contains_any(gluten):
            return False

    if "dairy-free" in preferences or "vegan" in preferences:
        if contains_any(dairy):
            return False

    if "nut-free" in preferences:
        if contains_any(nuts):
            return False

    # Low-carb and high-protein require reliable nutritional data.
    # They are intentionally not treated as verified filters here.

    return True


if __name__ == "__main__":
    search = input("Search for a recipe: ").strip()

    if not search:
        print("Please enter a recipe name.")
    else:
        try:
            recipes = search_recipes(search)

            if not recipes:
                print("No recipes found.")

            for recipe in recipes[:5]:
                formatted_recipe = format_recipe(recipe)
                print(f"\n{formatted_recipe['name']}")
                print("Ingredients:")

                for ingredient in formatted_recipe['ingredients']:
                    print(f"- {ingredient['measure']} {ingredient['name']}")
                    
        except (requests.RequestException, ValueError):
            print("Could not retrieve recipes. Please try again.")