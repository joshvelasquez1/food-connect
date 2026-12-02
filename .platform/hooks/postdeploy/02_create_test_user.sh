#!/bin/bash
set -e

cd /var/app/current

source /var/app/venv/*/bin/activate

python manage.py shell <<'PY'
import os
from django.contrib.auth import get_user_model

User = get_user_model()

username = os.environ["TEST_LOGIN_USERNAME"]
email = os.environ["TEST_LOGIN_EMAIL"]
password = os.environ["TEST_LOGIN_PASSWORD"]

user, created = User.objects.get_or_create(
    username=username,
    defaults={"email": email}
)

user.email = email
user.is_staff = True
user.is_superuser = True
user.is_active = True
user.set_password(password)
user.save()

print(f"Admin account '{username}' is ready.")
print(f"is_staff: {user.is_staff}")
print(f"is_superuser: {user.is_superuser}")
PY
