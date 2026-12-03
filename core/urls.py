from django.contrib import admin
from django.urls import include, path
#from backend.groceries.views import default
#from backend.mealplans.views import default
from backend.users.views import (
    home_page,
    profile_page,
    planner_page,
    remove_meal_entry,
    store_page,
    login_page,
    database_viewer,
)
from backend.recipes.views import (
    recipe_search,
    recipe_ingredient_search,
    recipe_detail,
    recipes_page,
    recipe_detail_page,
    save_recipe_to_meal_plan,
)
from backend.groceries.views import (
    grocery_list,
    update_grocery_prices
)

urlpatterns = [
    path("admin/", admin.site.urls),

    #Login
    path("", login_page, name="login"),
    path("", login_page, name="logout"),

    # Homepage
    path("home/", home_page, name="home"),

    # User pages
    path("profile-page/", profile_page, name="profile"),
    path("home-page/planner/", planner_page, name="planner"),
    path("home-page/planner/remove-entry/", remove_meal_entry, name="remove_meal_entry"),

    # Recipe API
    path("recipes/", recipes_page, name="recipes"),
    path("recipes/search/", recipe_search, name="recipe_search"),
    path("recipes/ingredient/", recipe_ingredient_search, name="recipe_ingredient_search"),
    path("recipes/<int:recipe_id>/", recipe_detail, name="recipe_detail"),
    path(
        "recipes/<int:recipe_id>/view/",
        recipe_detail_page,
        name="recipe_detail_page",
    ),
    path("save_recipe_to_meal_plan/", save_recipe_to_meal_plan, name="save_recipe_to_meal_plan"),

    #Grocery List
     path("update-prices/", update_grocery_prices, name="update_grocery_prices"),
    path("list/", grocery_list, name="grocery_list"),
    path("groceries/", include("backend.groceries.urls")),

    #Stores
    path("stores/", store_page, name="stores" ),

    #JUST FOR TESTING
    path("database-viewer/", database_viewer, name="database_viewer"),
]