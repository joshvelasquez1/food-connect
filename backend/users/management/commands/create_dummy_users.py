
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from backend.users.models import UserPreferences


DUMMY_USERS = [
    {
        "username": "jdoe",
        "first_name": "John",
        "last_name": "Doe",
        "email": "john.doe@example.com",
        "diet": ["high-protein"],
        "allergies": ["peanuts"],
        "foods": ["Chicken", "Rice", "Broccoli"],
    },
    {
        "username": "asmith",
        "first_name": "Anna",
        "last_name": "Smith",
        "email": "anna.smith@example.com",
        "diet": ["vegetarian"],
        "allergies": [],
        "foods": ["Pasta", "Mushrooms", "Spinach"],
    },
    {
        "username": "mjackson",
        "first_name": "Michael",
        "last_name": "Jackson",
        "email": "michael.jackson@example.com",
        "diet": ["gluten-free"],
        "allergies": ["dairy"],
        "foods": ["Salmon", "Potatoes", "Apples"],
    },
    {
        "username": "emiller",
        "first_name": "Emily",
        "last_name": "Miller",
        "email": "emily.miller@example.com",
        "diet": ["vegan"],
        "allergies": ["soy"],
        "foods": ["Tofu", "Quinoa", "Avocados"],
    },
    {
        "username": "dgarcia",
        "first_name": "Daniel",
        "last_name": "Garcia",
        "email": "daniel.garcia@example.com",
        "diet": ["low-carb"],
        "allergies": [],
        "foods": ["Eggs", "Steak", "Cauliflower"],
    },
    {
        "username": "lwilliams",
        "first_name": "Laura",
        "last_name": "Williams",
        "email": "laura.williams@example.com",
        "diet": ["pescatarian"],
        "allergies": ["shellfish"],
        "foods": ["Tuna", "Salmon", "Rice"],
    },
    {
        "username": "rjones",
        "first_name": "Ryan",
        "last_name": "Jones",
        "email": "ryan.jones@example.com",
        "diet": ["dairy-free"],
        "allergies": [],
        "foods": ["Chicken", "Sweet Potatoes", "Bananas"],
    },
    {
        "username": "klee",
        "first_name": "Kevin",
        "last_name": "Lee",
        "email": "kevin.lee@example.com",
        "diet": ["high-protein"],
        "allergies": ["tree nuts"],
        "foods": ["Beef", "Eggs", "Greek Yogurt"],
    },
    {
        "username": "bthomas",
        "first_name": "Brianna",
        "last_name": "Thomas",
        "email": "brianna.thomas@example.com",
        "diet": ["vegetarian", "gluten-free"],
        "allergies": [],
        "foods": ["Beans", "Potatoes", "Strawberries"],
    },
    {
        "username": "cwhite",
        "first_name": "Chris",
        "last_name": "White",
        "email": "chris.white@example.com",
        "diet": [],
        "allergies": [],
        "foods": ["Pizza", "Burgers", "Pasta"],
    },
]


class Command(BaseCommand):
    help = "Create 10 Food Connect dummy users"

    def handle(self, *args, **options):
        created_count = 0

        for data in DUMMY_USERS:
            user, created = User.objects.get_or_create(
                username=data["username"],
                defaults={
                    "first_name": data["first_name"],
                    "last_name": data["last_name"],
                    "email": data["email"],
                },
            )

            if created:
                user.set_password("FoodConnect123!")
                user.save()
                created_count += 1

            UserPreferences.objects.update_or_create(
                user=user,
                defaults={
                    "dietary_restrictions": data["diet"],
                    "allergies": data["allergies"],
                    "favorite_foods": data["foods"],
                },
            )

        self.stdout.write(
            self.style.SUCCESS(
                f"Finished. Created {created_count} new dummy users."
            )
        )
