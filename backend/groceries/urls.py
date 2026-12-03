from django.urls import path
from . import views

urlpatterns = [
    path(
        "update-prices/",
        views.update_grocery_prices,
        name="update_grocery_prices",
    ),
]