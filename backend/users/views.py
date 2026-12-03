from collections import defaultdict
from datetime import date, timedelta
from decimal import Decimal, InvalidOperation
from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render
from django.db import connection
from django.contrib.auth import authenticate, login, get_user_model
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.utils import timezone
from django.urls import reverse
from urllib.parse import urlencode
from backend.users.models import UserPreferences
from backend.mealplans.models import MealPlan, MealPlanEntry, MealPlanIngredient
from django.contrib.auth.decorators import login_required

@login_required
def home_page(request):

    recent_recipes = request.session.get("recent_recipes", [])

    return render(request, "home.html", {
        "recent_recipes": recent_recipes
    })

@login_required
def planner_page(request):

    today = timezone.localdate()

    week_value = request.GET.get("week")

    try:
        selected_date = date.fromisoformat(week_value) if week_value else today
    except ValueError:
        selected_date = today

    week_start = selected_date - timedelta(days=selected_date.weekday())
    week_end = week_start + timedelta(days=6)

    meal_plan = MealPlan.objects.filter(
        user=request.user,
        week_start=week_start
    ).first()

    entries = MealPlanEntry.objects.filter(
        meal_plan__user=request.user,
        date__range=(week_start, week_end)
    ).select_related(
        "recipe"
    ).prefetch_related(
        "recipe__recipeingredient_set__ingredient"
    )

    meal_lookup = defaultdict(list)

    for entry in entries:
        meal_lookup[(entry.date, entry.meal_type)].append({
            "entry_id": entry.id,
            "recipe": entry.recipe,
        })

    days = []

    for day_number in range(7):

        current_date = week_start + timedelta(days=day_number)

        days.append({
            "date": current_date,
            "label": current_date.strftime("%a"),

            "breakfast": meal_lookup[(current_date, "breakfast")],
            "lunch": meal_lookup[(current_date, "lunch")],
            "dinner": meal_lookup[(current_date, "dinner")],
        })

    ingredient_totals = {}

    for entry in entries:

        recipe_ingredients = entry.recipe.recipeingredient_set.all()

        for item in recipe_ingredients:

            ingredient_name = " ".join(item.ingredient.name.split())
            unit = " ".join(item.unit.split())

            key = (
                ingredient_name.casefold(),
                unit.casefold()
            )

            if key not in ingredient_totals:
                ingredient_totals[key] = {
                    "name": ingredient_name,
                    "unit": unit,
                    "quantity": Decimal("0")
                }

            ingredient_totals[key]["quantity"] += item.quantity
            
    if request.method == "POST":

        if meal_plan is None:

            meal_plan = MealPlan.objects.create(
                user=request.user,
                week_start=week_start
            )

        ingredient_count = int(request.POST.get("ingredient_count", 0))

        for i in range(ingredient_count):

            key = request.POST.get(f"ingredient_key_{i}", "")
            name = request.POST.get(f"name_{i}", "").strip()
            quantity = request.POST.get(f"quantity_{i}", "0")
            unit = request.POST.get(f"unit_{i}", "").strip()

            removed = request.POST.get(f"delete_{i}") == "on"

            if not key:
                continue

            try:
                quantity = Decimal(quantity)
            except InvalidOperation:
                continue

            if not name or quantity < 0:
                continue

            MealPlanIngredient.objects.update_or_create(
                meal_plan=meal_plan,
                ingredient_key=key,
                defaults={
                    "ingredient_name": name,
                    "quantity": quantity,
                    "unit": unit,
                    "is_removed": removed,
                }
            )

        # Add a new ingredient
        
        new_name = " ".join(request.POST.get("new_name", "").split())
        new_quantity = request.POST.get("new_quantity", "0")
        new_unit = " ".join(request.POST.get("new_unit", "").split())

        if new_name:
            try:
                new_quantity = Decimal(new_quantity)

                if new_quantity >= 0:

                    key = f"{new_name.casefold()}|{new_unit.casefold()}"

                    existing = MealPlanIngredient.objects.filter(
                        meal_plan=meal_plan,
                        ingredient_key=key
                    ).first()

                    if existing:
                        existing.quantity += new_quantity
                        existing.is_removed = False
                        existing.save()
                    else:
                        MealPlanIngredient.objects.create(
                            meal_plan=meal_plan,
                            ingredient_key=key,
                            ingredient_name=new_name,
                            quantity=new_quantity,
                            unit=new_unit,
                            is_removed=False
                        )

            except InvalidOperation:
                pass


        # Return to the same week after saving
        return redirect(
            f"{request.path}?week={week_start.isoformat()}"
        )

    saved_ingredients = {}

    if meal_plan:

        saved_ingredients = {
            item.ingredient_key.casefold(): item
            for item in meal_plan.custom_ingredients.all()
        }

    combined_ingredients = []

    for key, item in ingredient_totals.items():

        ingredient_key = f"{key[0]}|{key[1]}"

        saved = saved_ingredients.get(ingredient_key.casefold())
        if saved and saved.is_removed:
            continue

        if saved:

            combined_ingredients.append({
                "key": ingredient_key,
                "name": saved.ingredient_name,
                "quantity": saved.quantity,
                "unit": saved.unit,
            })

        else:

            combined_ingredients.append({
                "key": ingredient_key,
                "name": item["name"],
                "quantity": item["quantity"],
                "unit": item["unit"],
            })

    # Include manually added ingredients
    original_keys = {
        f"{key[0]}|{key[1]}"
        for key in ingredient_totals.keys()
    }

    for key, saved in saved_ingredients.items():

        if key.casefold() not in {k.casefold() for k in original_keys} and not saved.is_removed:
            combined_ingredients.append({
                "key": key,
                "name": saved.ingredient_name,
                "quantity": saved.quantity,
                "unit": saved.unit,
            })

    combined_ingredients.sort(
        key=lambda item: item["name"].lower()
    )

    # Send information to planner.html
    context = {
        "days": days,

        "week_start": week_start,
        "week_end": week_end,

        "previous_week": week_start - timedelta(days=7),
        "next_week": week_start + timedelta(days=7),

        "combined_ingredients": combined_ingredients,
    }

    return render(request, "planner.html", context)

@login_required
def remove_meal_entry(request):
    if request.method == "POST":
        entry_id = request.POST.get("entry_id")
        week_param = request.POST.get("week", "").strip()

        MealPlanEntry.objects.filter(
            id=entry_id,
            meal_plan__user=request.user,
        ).delete()

        planner_url = reverse("planner")
        if week_param:
            return redirect(f"{planner_url}?{urlencode({'week': week_param})}")
        return redirect(planner_url)

    return redirect("planner")

def login_page(request):

    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        User = get_user_model()

        try:
            user_account = User.objects.get(email=email)

            user = authenticate(
                request,
                username=user_account.get_username(),
                password=password
            )

        except User.DoesNotExist:
            user = None

        if user is not None:
            login(request, user)

            next_url = request.GET.get("next")

            if next_url:
                return redirect(next_url)

            return redirect("home")

        return render(request, "login.html", {
            "error": "Invalid email or password."
        })

    return render(request, "login.html")

def store_page(request):
    return render(request, 'stores.html')

@login_required
def profile_page(request):

    preferences, created = UserPreferences.objects.get_or_create(
        user=request.user
    )

    if request.method == "POST":

        allowed_preferences = [
            "vegetarian",
            "vegan",
            "gluten-free",
            "dairy-free",
            "nut-free",
            "low-carb",
            "high-protein",
            "pescatarian",
        ]

        selected_preferences = request.POST.getlist(
            "dietary_restrictions"
        )

        preferences.dietary_restrictions = [
            preference
            for preference in selected_preferences
            if preference in allowed_preferences
        ]

        preferences.save()

        return redirect("profile")

    return render(request, "profile.html", {
        "selected_preferences": preferences.dietary_restrictions,
    })

#JUST FOR TESTING
#@staff_member_required
def database_viewer(request):
    tables = []

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT table_name
            FROM information_schema.tables
            WHERE table_schema = 'public'
            ORDER BY table_name;
        """)
        all_tables = [row[0] for row in cursor.fetchall()]

        table_names = [
            table for table in all_tables
            if table.startswith("recipes_")
            or table.startswith("users_")
            or table == "auth_user"
        ]
        selected_table = request.GET.get("table", "")

        if selected_table not in table_names:
            selected_table = table_names[0] if table_names else ""

        if selected_table:
            cursor.execute(
                f'SELECT * FROM "{selected_table}" LIMIT 100'
            )
            columns = [col[0] for col in cursor.description]
            rows = cursor.fetchall()

            tables = {
                "columns": columns,
                "rows": rows,
                "selected": selected_table,
                "table_names": table_names,
            }

    return render(request, "database_viewer.html", {
        "tables": tables
    })
