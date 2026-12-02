from django.db import models
from django.conf import settings
from backend.recipes.models import Recipe

class MealPlan(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="mealplans"
    )

    week_start = models.DateField()

    def __str__(self):
        return f"Meal Plan for {self.user.username} starting {self.week_start}"


class MealPlanEntry(models.Model):

    MEAL_TYPES = [
        ("breakfast", "Breakfast"),
        ("lunch", "Lunch"),
        ("dinner", "Dinner"),
        ("snack", "Snack"),
    ]

    meal_type = models.CharField(
        max_length=20,
        choices=MEAL_TYPES
    )

    meal_plan = models.ForeignKey(
        MealPlan,
        on_delete=models.CASCADE,
        related_name="entries"
    )

    recipe = models.ForeignKey(
        Recipe,
        on_delete=models.CASCADE
    )

    date = models.DateField()

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["meal_plan", "recipe", "date", "meal_type"],
                name="unique_recipe_per_meal_slot"
            )
        ]

    def __str__(self):
        return f"{self.meal_type.capitalize()} on {self.date} for {self.meal_plan}"

class MealPlanIngredient(models.Model):
    meal_plan = models.ForeignKey(
        MealPlan,
        on_delete=models.CASCADE,
        related_name="custom_ingredients"
    )
    ingredient_key = models.CharField(max_length=250)
    ingredient_name = models.CharField(max_length=150)
    quantity = models.DecimalField(max_digits=8, decimal_places=2)
    unit = models.CharField(max_length=50, blank=True)
    is_removed = models.BooleanField(default=False)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["meal_plan", "ingredient_key"],
                name="unique_meal_plan_ingredient"
            )
        ]

    def __str__(self):
        return self.ingredient_name