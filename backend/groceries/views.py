
from decimal import Decimal

from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from backend.groceries.models import (
    GroceryList,
    GroceryListItem,
    GroceryPrice,
)
from backend.groceries.price_service import (
    save_grocery_price,
    GROCERY_PRICE_SERIES,
)
from backend.mealplans.models import MealPlan
from backend.recipes.models import Ingredient


@staff_member_required
@require_POST
def update_grocery_prices(request):
    results = {
        "saved": [],
        "unavailable": [],
        "errors": [],
    }

    for ingredient in GROCERY_PRICE_SERIES:
        try:
            result = save_grocery_price(ingredient)

            if result:
                results["saved"].append({
                    "ingredient": ingredient,
                    "price": str(result.average_price),
                    "unit": result.price_unit,
                })
            else:
                results["unavailable"].append(ingredient)

        except Exception as error:
            results["errors"].append({
                "ingredient": ingredient,
                "error": str(error),
            })

    return JsonResponse({
        "message": "Grocery price update completed.",
        "total": len(GROCERY_PRICE_SERIES),
        **results,
    })


@login_required
def grocery_list(request):
    week_start = request.GET.get("week")

    meal_plans = MealPlan.objects.filter(
        user=request.user
    ).order_by("-week_start")

    if week_start:
        meal_plan = meal_plans.filter(
            week_start=week_start
        ).first()
    else:
        meal_plan = meal_plans.first()

    if not meal_plan:
        return render(request, "grocery_list.html", {
            "grocery_items": [],
            "grocery_prices": GroceryPrice.objects.select_related(
                "ingredient"
            ).all(),
            "meal_plan": None,
        })

    grocery_list, _ = GroceryList.objects.get_or_create(
        user=request.user,
        name=f"Meal Plan - {meal_plan.week_start}"
    )

    # Collect ingredients from all planned recipes.
    ingredient_totals = {}

    for entry in meal_plan.entries.prefetch_related(
        "recipe__recipeingredient_set__ingredient"
    ):
        for recipe_item in entry.recipe.recipeingredient_set.all():
            key = (recipe_item.ingredient_id, recipe_item.unit)

            if key not in ingredient_totals:
                ingredient_totals[key] = {
                    "ingredient": recipe_item.ingredient,
                    "quantity": Decimal("0"),
                    "unit": recipe_item.unit,
                }

            ingredient_totals[key]["quantity"] += recipe_item.quantity

    # Collect custom ingredients.
    for custom_item in meal_plan.custom_ingredients.filter(
        is_removed=False
    ):
        ingredient, _ = Ingredient.objects.get_or_create(
            name=custom_item.ingredient_name
        )

        key = (ingredient.id, custom_item.unit)

        if key not in ingredient_totals:
            ingredient_totals[key] = {
                "ingredient": ingredient,
                "quantity": Decimal("0"),
                "unit": custom_item.unit,
            }

        ingredient_totals[key]["quantity"] += custom_item.quantity

    # Create missing grocery items without overwriting user edits.
    for item in ingredient_totals.values():
        GroceryListItem.objects.get_or_create(
            grocery_list=grocery_list,
            ingredient=item["ingredient"],
            unit=item["unit"],
            defaults={
                "quantity": item["quantity"],
            }
        )

    grocery_items = grocery_list.items.select_related(
        "ingredient"
    ).all()

    grocery_prices = GroceryPrice.objects.select_related(
        "ingredient"
    ).all()

    return render(request, "grocery_list.html", {
        "grocery_items": grocery_items,
        "grocery_prices": grocery_prices,
        "meal_plan": meal_plan,
    })
