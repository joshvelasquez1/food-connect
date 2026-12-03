
from decimal import Decimal


# ============================================================
# INGREDIENT NAME ALIASES
# ============================================================

GROCERY_PRICE_ALIASES = {
    # Eggs
    "egg": "eggs",
    "whole egg": "eggs",
    "whole eggs": "eggs",
    "large eggs": "eggs",
    "medium eggs": "eggs",

    # Milk
    "whole milk": "milk",
    "skim milk": "milk",
    "2% milk": "milk",

    # Chicken
    "chicken breasts": "chicken breast",
    "boneless chicken breast": "chicken breast",
    "chicken thighs": "chicken",
    "chicken legs": "chicken",
    "chicken leg": "chicken",
    "drumsticks": "chicken",

    # Beef
    "ground chuck": "ground beef",
    "minced beef": "ground beef",
    "lean ground beef": "ground beef",

    # Fruits
    "banana": "bananas",
    "apple": "apples",
    "strawberry": "strawberries",
    "blueberry": "blueberries",
    "orange": "oranges",

    # Vegetables
    "tomato": "tomatoes",
    "potato": "potatoes",
    "onion": "onions",
    "carrot": "carrots",
    "garlic clove": "garlic",
    "garlic cloves": "garlic",

    # Rice and pasta
    "white rice": "rice",
    "long grain rice": "rice",
    "long-grain rice": "rice",
    "brown rice": "rice",
    "uncooked rice": "rice",
    "spaghetti": "pasta",
    "macaroni": "pasta",

    # Flour
    "all purpose flour": "flour",
    "all-purpose flour": "flour",
    "plain flour": "flour",

    # Bread
    "white bread": "bread",
    "whole wheat bread": "bread",

    # Cheese
    "cheddar": "cheddar cheese",
    "american cheese slices": "american cheese",
}


# ============================================================
# VOLUME CONVERSIONS
# All values are converted to US cups.
# ============================================================

VOLUME_TO_CUPS = {
    "cup": Decimal("1"),
    "cups": Decimal("1"),
    "c": Decimal("1"),

    "gallon": Decimal("16"),
    "gallons": Decimal("16"),
    "gal": Decimal("16"),

    "quart": Decimal("4"),
    "quarts": Decimal("4"),
    "qt": Decimal("4"),

    "pint": Decimal("2"),
    "pints": Decimal("2"),
    "pt": Decimal("2"),

    "fluid ounce": Decimal("0.125"),
    "fluid ounces": Decimal("0.125"),
    "fl oz": Decimal("0.125"),
    "floz": Decimal("0.125"),

    "tablespoon": Decimal("0.0625"),
    "tablespoons": Decimal("0.0625"),
    "tbsp": Decimal("0.0625"),
    "tbs": Decimal("0.0625"),

    "teaspoon": Decimal("0.0208333333"),
    "teaspoons": Decimal("0.0208333333"),
    "tsp": Decimal("0.0208333333"),

    "ml": Decimal("0.00422675"),
    "milliliter": Decimal("0.00422675"),
    "milliliters": Decimal("0.00422675"),

    "liter": Decimal("4.22675"),
    "liters": Decimal("4.22675"),
    "litre": Decimal("4.22675"),
    "litres": Decimal("4.22675"),
    "l": Decimal("4.22675"),
}


# ============================================================
# WEIGHT CONVERSIONS
# All values are converted to pounds.
# ============================================================

WEIGHT_TO_LB = {
    "lb": Decimal("1"),
    "lbs": Decimal("1"),
    "pound": Decimal("1"),
    "pounds": Decimal("1"),

    "oz": Decimal("0.0625"),
    "ounce": Decimal("0.0625"),
    "ounces": Decimal("0.0625"),

    "g": Decimal("0.00220462262"),
    "gram": Decimal("0.00220462262"),
    "grams": Decimal("0.00220462262"),

    "kg": Decimal("2.20462262"),
    "kilogram": Decimal("2.20462262"),
    "kilograms": Decimal("2.20462262"),

    "mg": Decimal("0.00000220462"),
    "milligram": Decimal("0.00000220462"),
    "milligrams": Decimal("0.00000220462"),
}


# ============================================================
# APPROXIMATE POUNDS PER US CUP
# Ingredient-specific because density varies.
# ============================================================

CUP_TO_LB = {
    # Baking
    "flour": Decimal("0.275"),
    "all-purpose flour": Decimal("0.275"),
    "bread flour": Decimal("0.275"),
    "whole wheat flour": Decimal("0.265"),
    "cake flour": Decimal("0.25"),
    "self-rising flour": Decimal("0.275"),
    "sugar": Decimal("0.44"),
    "white sugar": Decimal("0.44"),
    "granulated sugar": Decimal("0.44"),
    "brown sugar": Decimal("0.47"),
    "packed brown sugar": Decimal("0.47"),
    "powdered sugar": Decimal("0.26"),
    "confectioners sugar": Decimal("0.26"),
    "cornstarch": Decimal("0.25"),
    "baking powder": Decimal("0.40"),
    "baking soda": Decimal("0.40"),
    "cocoa powder": Decimal("0.20"),
    "oats": Decimal("0.20"),
    "rolled oats": Decimal("0.20"),
    "breadcrumbs": Decimal("0.25"),
    "bread crumbs": Decimal("0.25"),
    "panko": Decimal("0.15"),
    "cornmeal": Decimal("0.35"),
    "couscous": Decimal("0.38"),
    "quinoa": Decimal("0.36"),
    "barley": Decimal("0.43"),

    # Rice, pasta, and grains
    "rice": Decimal("0.408"),
    "white rice": Decimal("0.408"),
    "long grain rice": Decimal("0.408"),
    "brown rice": Decimal("0.42"),
    "basmati rice": Decimal("0.40"),
    "jasmine rice": Decimal("0.40"),
    "pasta": Decimal("0.25"),
    "macaroni": Decimal("0.25"),
    "spaghetti": Decimal("0.22"),
    "lentils": Decimal("0.40"),
    "dry beans": Decimal("0.40"),
    "black beans": Decimal("0.40"),
    "chickpeas": Decimal("0.40"),

    # Dairy
    "cheese": Decimal("0.25"),
    "cheddar cheese": Decimal("0.25"),
    "mozzarella": Decimal("0.25"),
    "parmesan": Decimal("0.25"),
    "shredded cheese": Decimal("0.25"),
    "butter": Decimal("0.50"),
    "margarine": Decimal("0.50"),
    "sour cream": Decimal("0.53"),
    "yogurt": Decimal("0.53"),
    "cream cheese": Decimal("0.50"),
    "cottage cheese": Decimal("0.54"),

    # Meat and seafood
    "ground beef": Decimal("0.50"),
    "ground turkey": Decimal("0.50"),
    "ground chicken": Decimal("0.50"),
    "chicken": Decimal("0.50"),
    "chicken breast": Decimal("0.50"),
    "chicken breasts": Decimal("0.50"),
    "cooked chicken": Decimal("0.30"),
    "shredded chicken": Decimal("0.30"),
    "bacon": Decimal("0.25"),
    "ham": Decimal("0.40"),
    "sausage": Decimal("0.50"),
    "tuna": Decimal("0.40"),
    "shrimp": Decimal("0.35"),

    # Fruits
    "applesauce": Decimal("0.54"),
    "blueberries": Decimal("0.32"),
    "strawberries": Decimal("0.33"),
    "raspberries": Decimal("0.27"),
    "blackberries": Decimal("0.34"),
    "grapes": Decimal("0.33"),
    "chopped apples": Decimal("0.30"),
    "bananas": Decimal("0.33"),
    "mashed bananas": Decimal("0.55"),
    "pineapple": Decimal("0.35"),
    "mango": Decimal("0.35"),
    "peaches": Decimal("0.35"),
    "watermelon": Decimal("0.33"),
    "oranges": Decimal("0.35"),
    "lemons": Decimal("0.35"),
    "limes": Decimal("0.35"),

    # Vegetables
    "potatoes": Decimal("0.44"),
    "mashed potatoes": Decimal("0.53"),
    "sweet potatoes": Decimal("0.44"),
    "tomatoes": Decimal("0.40"),
    "chopped tomatoes": Decimal("0.40"),
    "onions": Decimal("0.35"),
    "chopped onions": Decimal("0.35"),
    "carrots": Decimal("0.31"),
    "chopped carrots": Decimal("0.31"),
    "celery": Decimal("0.23"),
    "chopped celery": Decimal("0.23"),
    "broccoli": Decimal("0.23"),
    "cauliflower": Decimal("0.27"),
    "spinach": Decimal("0.22"),
    "mushrooms": Decimal("0.15"),
    "bell pepper": Decimal("0.25"),
    "bell peppers": Decimal("0.25"),
    "corn": Decimal("0.32"),
    "peas": Decimal("0.34"),
    "cucumber": Decimal("0.27"),
    "zucchini": Decimal("0.22"),
    "lettuce": Decimal("0.11"),
    "cabbage": Decimal("0.31"),
    "garlic": Decimal("0.30"),

    # Nuts, seeds, and other ingredients
    "almonds": Decimal("0.34"),
    "walnuts": Decimal("0.30"),
    "peanuts": Decimal("0.34"),
    "pecans": Decimal("0.27"),
    "chocolate chips": Decimal("0.38"),
    "peanut butter": Decimal("0.60"),
    "honey": Decimal("0.75"),
    "raisins": Decimal("0.32"),
    "coconut": Decimal("0.25"),
    "shredded coconut": Decimal("0.25"),
}


# ============================================================
# APPROXIMATE WEIGHT PER INDIVIDUAL ITEM, IN POUNDS
# ============================================================

COUNT_TO_LB = {
        "bell pepper": {
        "each": Decimal("0.30"),
        "medium": Decimal("0.30"),
        "large": Decimal("0.40"),
        "small": Decimal("0.20"),
    },
    "celery": {
        "each": Decimal("0.15"),
    },
    "cucumber": {
        "each": Decimal("0.75"),
        "medium": Decimal("0.75"),
        "large": Decimal("1.00"),
        "small": Decimal("0.50"),
    },
    "zucchini": {
        "each": Decimal("0.50"),
        "medium": Decimal("0.50"),
        "large": Decimal("0.75"),
        "small": Decimal("0.25"),
    },
    "mushrooms": {
        "each": Decimal("0.02"),
    },
    "cloves": {
        "each": Decimal("0.01"),
    },
    "potatoes": {
        "each": Decimal("0.375"),
        "medium": Decimal("0.375"),
        "large": Decimal("0.50"),
        "small": Decimal("0.25"),
    },
    "sweet potatoes": {
        "each": Decimal("0.375"),
        "medium": Decimal("0.375"),
        "large": Decimal("0.50"),
        "small": Decimal("0.25"),
    },
    "tomatoes": {
        "each": Decimal("0.30"),
        "medium": Decimal("0.30"),
        "large": Decimal("0.40"),
        "small": Decimal("0.20"),
    },
    "bananas": {
        "each": Decimal("0.30"),
        "medium": Decimal("0.30"),
        "large": Decimal("0.40"),
        "small": Decimal("0.20"),
    },
    "apples": {
        "each": Decimal("0.375"),
        "medium": Decimal("0.375"),
        "large": Decimal("0.45"),
        "small": Decimal("0.25"),
    },
    "oranges": {
        "each": Decimal("0.35"),
        "medium": Decimal("0.35"),
        "large": Decimal("0.45"),
        "small": Decimal("0.25"),
    },
    "onions": {
        "each": Decimal("0.375"),
        "medium": Decimal("0.375"),
        "large": Decimal("0.50"),
        "small": Decimal("0.20"),
    },
    "carrots": {
        "each": Decimal("0.15"),
        "medium": Decimal("0.15"),
        "large": Decimal("0.20"),
        "small": Decimal("0.10"),
    },
    "lemons": {
        "each": Decimal("0.25"),
        "medium": Decimal("0.25"),
        "large": Decimal("0.30"),
        "small": Decimal("0.15"),
    },
    "limes": {
        "each": Decimal("0.15"),
        "medium": Decimal("0.15"),
        "large": Decimal("0.20"),
        "small": Decimal("0.10"),
    },
    "bell peppers": {
        "each": Decimal("0.30"),
        "medium": Decimal("0.30"),
        "large": Decimal("0.40"),
        "small": Decimal("0.20"),
    },
    "chicken breast": {
        "each": Decimal("0.50"),
        "medium": Decimal("0.50"),
        "large": Decimal("0.625"),
        "small": Decimal("0.375"),
    },
    "eggs": {
        "each": Decimal("0.125"),
        "large": Decimal("0.125"),
        "medium": Decimal("0.115"),
        "small": Decimal("0.10"),
    },
    "garlic": {
        "clove": Decimal("0.01"),
        "cloves": Decimal("0.01"),
        "each": Decimal("0.01"),
    },
}


# ============================================================
# MAIN CONVERSION FUNCTION
# Returns quantity in BLS price units.
# ============================================================

def calculate_ingredient_cost(
    quantity,
    unit,
    price_unit,
    ingredient_name=""
    ):

    unit = (unit or "").strip().lower()
    price_unit = (price_unit or "").strip().lower()
    ingredient_name = (ingredient_name or "").strip().lower()
    ingredient_name = GROCERY_PRICE_ALIASES.get(
        ingredient_name,
        ingredient_name
    )
    # Normalize a few common unit variations.
    unit_aliases = {
        "pcs": "each",
        "pc": "each",
        "piece": "each",
        "pieces": "each",
        "whole": "each",
        "clove": "cloves",
        "sticks": "stick",
        "stick": "stick",
        "slices": "slice",
        "slice": "slice",
        "cans": "can",
        "packages": "package",
        "packets": "package",
    }
    unit = unit_aliases.get(unit, unit)

    # BLS price per pound.
    if price_unit in ("lb", "pound", "pounds"):
        if unit in WEIGHT_TO_LB:
            return quantity * WEIGHT_TO_LB[unit]

        if unit in VOLUME_TO_CUPS:
            pounds_per_cup = CUP_TO_LB.get(ingredient_name)
            if pounds_per_cup is None:
                return None

            return (
                quantity
                * VOLUME_TO_CUPS[unit]
                * pounds_per_cup
            )

        item_weights = COUNT_TO_LB.get(ingredient_name, {})
        if unit in item_weights:
            return quantity * item_weights[unit]

        return None

    # BLS price per gallon.
    if price_unit in ("gallon", "gallons"):
        if unit in ("gallon", "gallons", "gal"):
            return quantity

        if unit in VOLUME_TO_CUPS:
            cups = quantity * VOLUME_TO_CUPS[unit]
            return cups / Decimal("16")

        return None

    # BLS price per dozen.
    if price_unit == "dozen":
        egg_units = {
            "": Decimal("0.0833333333"),
            "each": Decimal("0.0833333333"),
            "egg": Decimal("0.0833333333"),
            "eggs": Decimal("0.0833333333"),
            "large": Decimal("0.0833333333"),
            "medium": Decimal("0.0833333333"),
            "small": Decimal("0.0833333333"),
            "dozen": Decimal("1"),
        }

        if unit in egg_units:
            return quantity * egg_units[unit]

        return None

    return None
