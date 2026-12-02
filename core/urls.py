from django.contrib import admin
from django.urls import path
#from backend.groceries.views import default
#from backend.mealplans.views import default
from backend.users.views import (
    home_page,
    profile_page,
    planner_page,
    store_page,
    login_page,
)
from backend.recipes.views import (
    recipe_search,
    recipe_ingredient_search,
    recipe_detail,
)
from backend.groceries.views import (
    grocery_page,
)

urlpatterns = [
    path("admin/", admin.site.urls),

    #Login
    path("", login_page, name="login"),

    # Homepage
    path("/home", home_page, name="home"),

    # User pages
    path("profile-page/", profile_page, name="profile"),
    path("home-page/planner/", planner_page, name="planner"),

    # Recipe API
    path("api/recipes", recipe_search, name="recipes"),
    path("api/recipes/search/", recipe_search, name="recipe_search"),
    path("api/recipes/ingredient/", recipe_ingredient_search, name="recipe_ingredient_search"),
    path("api/recipes/<int:recipe_id>/", recipe_detail, name="recipe_detail"),

    #Grocery List
    path("api/groceries", grocery_page, name="grocery_list", ),

    #Stores
    path("api/stores", store_page, name="stores" )
]