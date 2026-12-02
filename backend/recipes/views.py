import requests
from django.http import JsonResponse
from django.views.decorators.http import require_GET
from .services import search_recipes_by_ingredient, get_recipe_by_id
from django.shortcuts import render
from .services import search_recipes, format_recipe
from datetime import timedelta
from decimal import Decimal, InvalidOperation
import re

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect
from django.utils.dateparse import parse_date

from backend.recipes.models import Recipe, Ingredient, RecipeIngredient
from backend.mealplans.models import MealPlan, MealPlanEntry
from backend.users.models import UserPreferences
from backend.groceries.models import GroceryPrice
from backend.groceries.price_service import save_recipe_ingredients
from django.contrib.auth.decorators import login_required
from backend.groceries.conversions import (
    GROCERY_PRICE_ALIASES,
    calculate_ingredient_cost,
)

from .services import (
    search_recipes,
    search_recipes_by_ingredient,
    get_recipe_by_id,
    format_recipe,
    recipe_matches_preferences,
)



def parse_recipe_measure(measure):
    """
    Extract a quantity and unit from measurements such as:
    2 cups, 1/2 cup, 1 1/2 cups, or 2.
    """
    match = re.match(
        r"^\s*(\d+(?:\.\d+)?(?:\s+\d+/\d+|/\d+)?)\s*(.*?)\s*$",
        measure or ""
    )

    if not match:
        return None, ""

    quantity_text = match.group(1)
    unit = match.group(2).strip().lower()

    try:
        parts = quantity_text.split()

        if len(parts) == 2:
            whole = Decimal(parts[0])
            numerator, denominator = parts[1].split("/")
            quantity = whole + Decimal(numerator) / Decimal(denominator)

        elif "/" in quantity_text:
            numerator, denominator = quantity_text.split("/")
            quantity = Decimal(numerator) / Decimal(denominator)

        else:
            quantity = Decimal(quantity_text)

        return quantity, unit

    except (InvalidOperation, ZeroDivisionError):
        return None, unit


def calculate_recipe_costs(recipe_ingredients):
    ingredient_costs = []
    total = Decimal("0")
    unavailable_count = 0

    for item in recipe_ingredients:

        name = item["name"].strip()
        measure = item.get("measure", "")

        price_name = GROCERY_PRICE_ALIASES.get(
            name.lower(),
            name
        )

        grocery_price = GroceryPrice.objects.filter(
            ingredient__name__iexact=price_name
        ).first()

        quantity, unit = parse_recipe_measure(measure)

        cost = None
        status = "Price unavailable"

        if grocery_price and quantity is not None:

            converted_quantity = calculate_ingredient_cost(
                quantity,
                unit,
                grocery_price.price_unit,
                price_name.lower()
            )

            if converted_quantity is not None:

                cost = (
                    grocery_price.average_price * converted_quantity
                ).quantize(Decimal("0.01"))

                total += cost
                status = "Estimated"

            else:
                status = "Unit not supported"

        unavailable = cost is None

        if unavailable:
            unavailable_count += 1

        ingredient_costs.append({
            "name": name,
            "measure": measure,
            "cost": cost,
            "status": status,
        })

    return {
        "ingredient_costs": ingredient_costs,
        "priced_subtotal": total,
        "unavailable_count": unavailable_count,
        "all_ingredients_priced": (
            bool(ingredient_costs) and unavailable_count == 0
        ),
    }

def get_user_preferences(request):
    if not request.user.is_authenticated:
        return []

    preferences = UserPreferences.objects.filter(
        user=request.user
    ).first()

    if preferences:
        return preferences.dietary_restrictions or []

    return []

@require_GET
def recipe_search(request):
    query = request.GET.get("q", "").strip()

    if not query:
        return JsonResponse(
            {"error": "Enter a recipe name using ?q=chicken"},
            status=400,
        )

    try:
        recipes = search_recipes(query)
        preferences = get_user_preferences(request)

        filtered_recipes = [
            recipe for recipe in recipes
            if recipe_matches_preferences(recipe, preferences)
        ]

        return JsonResponse({
            "recipes": [
                format_recipe(recipe)
                for recipe in filtered_recipes
            ],
        })

    except (requests.RequestException, ValueError):
        return JsonResponse(
            {"error": "Could not retrieve recipes. Please try again."},
            status=502,
        )
    
@require_GET
def recipe_ingredient_search(request):
    ingredient = request.GET.get("ingredient", "").strip()

    if not ingredient:
        return JsonResponse(
            {"error": "Enter an ingredient using ?ingredient=chicken"},
            status=400,
        )

    try:
        meals = search_recipes_by_ingredient(ingredient)
        preferences = get_user_preferences(request)

        filtered_recipes = []

        for meal in meals:
            recipe_id = meal.get("idMeal")

            if not recipe_id:
                continue

            if preferences:
                full_recipe = get_recipe_by_id(recipe_id)

                # Don't show a recipe if its ingredients
                # cannot be checked against saved preferences.
                if not full_recipe:
                    continue

                if not recipe_matches_preferences(
                    full_recipe, preferences
                ):
                    continue

            filtered_recipes.append({
                "id": recipe_id,
                "name": meal.get("strMeal"),
                "image": meal.get("strMealThumb"),
            })

        return JsonResponse({
            "recipes": filtered_recipes,
        })

    except (requests.RequestException, ValueError):
        return JsonResponse(
            {"error": "Could not retrieve recipes. Please try again."},
            status=502,
        )

@require_GET
def recipe_detail(request, recipe_id):
    try:
        recipe = get_recipe_by_id(recipe_id)

        if not recipe:
            return JsonResponse({"error": "Recipe not found."}, status=404)

        return JsonResponse({"recipe": format_recipe(recipe)})
    except (requests.RequestException, ValueError):
        return JsonResponse(
            {"error": "Could not retrieve recipe details. Please try again."},
            status=502,
        )


def recipe_detail_page(request, recipe_id):

    recipe_data = get_recipe_by_id(recipe_id)

    if not recipe_data:
        return render(request, "recipe_detail.html", {
            "recipe": None
        })

    recipe = format_recipe(recipe_data)

    # Automatically add recipe ingredients to the database
    save_recipe_ingredients(
        recipe.get("ingredients", [])
    )

    # Calculate estimated grocery costs
    cost_data = calculate_recipe_costs(
        recipe.get("ingredients", [])
    )

    recent_recipes = request.session.get("recent_recipes", [])

    recent_recipes = [
        item for item in recent_recipes
        if item["id"] != recipe["id"]
    ]

    recent_recipes.insert(0, {
        "id": recipe["id"],
        "name": recipe["name"],
        "image": recipe["image"]
    })

    request.session["recent_recipes"] = recent_recipes[:5]

    context = {
        "recipe": recipe,
        **cost_data,
    }

    return render(request, "recipe_detail.html", context)

def recipes_page(request):
    return render(request, "recipes.html")

@login_required
def save_recipe_to_meal_plan(request):
    if request.method != "POST":
        return redirect("recipes")

    recipe_id = request.POST.get("recipe_id")
    planned_date = parse_date(request.POST.get("planned_date", ""))
    meal_type = request.POST.get("meal_type", "").lower()

    valid_meal_types = ["breakfast", "lunch", "dinner", "snack"]

    if not recipe_id or not planned_date or meal_type not in valid_meal_types:
        messages.error(request, "Please provide a valid date and meal type.")
        return redirect("recipes")

    try:
        meal_data = get_recipe_by_id(recipe_id)

        if not meal_data:
            messages.error(request, "Recipe could not be found.")
            return redirect("recipes")

        recipe_data = format_recipe(meal_data)

        recipe, created = Recipe.objects.get_or_create(
            external_id=str(recipe_id),
            defaults={
                "name": recipe_data["name"],
                "instructions": recipe_data["instructions"],
                "description": (
                    f'{recipe_data.get("area", "")} '
                    f'{recipe_data.get("category", "")}'
                ),
                "image": recipe_data.get("image", ""),
            }
        )

        if created:
            for item in recipe_data.get("ingredients", []):

                ingredient, _ = Ingredient.objects.get_or_create(
                    name=item["name"].strip()
                )

                measure = item.get("measure", "").strip()

                match = re.match(
                    r"^\s*(\d+(?:\.\d+)?)\s*(.*)$",
                    measure
                )

                if match:
                    quantity = Decimal(match.group(1))
                    unit = match.group(2).strip() or "unit"
                else:
                    quantity = Decimal("0")
                    unit = measure or "As needed"

                RecipeIngredient.objects.get_or_create(
                    recipe=recipe,
                    ingredient=ingredient,
                    defaults={
                        "quantity": quantity,
                        "unit": unit,
                    }
                )

        week_start = planned_date - timedelta(days=planned_date.weekday())

        meal_plan, _ = MealPlan.objects.get_or_create(
            user=request.user,
            week_start=week_start
        )

        entry, entry_created = MealPlanEntry.objects.get_or_create(
            meal_plan=meal_plan,
            recipe=recipe,
            date=planned_date,
            meal_type=meal_type
        )

        if entry_created:
            messages.success(
                request,
                f"{recipe.name} was added to your meal planner!"
            )
        else:
            messages.info(
                request,
                "This recipe is already saved for that meal and date."
            )

        return redirect(
            "recipe_detail_page",
            recipe_id=recipe_id
        )

    except Exception as error:
        messages.error(
            request,
            "There was a problem saving this recipe. Please try again."
        )
        return redirect("recipes")