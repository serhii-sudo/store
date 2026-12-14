import os

import django
from django.contrib.auth import get_user_model

from django.test.utils import setup_test_environment
from django.urls import reverse


os.environ.setdefault("DJANGO_SETTINGS_MODULE", "store.settings")

django.setup()

setup_test_environment()

User = get_user_model()
from user.models import TelegramAuth

from django.test import Client  # noqa: E402


def before_scenario(context, scenario):
    """Создаёт новый тестовый HTTP-клиент Django.
    Позволяет имитировать запросы к твоему приложению"""

    context.client = Client()

    context.cleanup_users = {"username": set(), "email": set()}

    context.telegram_auth_existing_ids = set(
        TelegramAuth.objects.values_list("id", flat=True)
    )
    # Передаём функцию в контекст Behave
    context.submit_registration_form = submit_registration_form


def after_scenario(context, scenario):
    """Автоматическое удаление username, email, id ...etc., после сценария.
    Применяем после каждого сценария."""

    for username in context.cleanup_users["username"]:
        User.objects.filter(username=username).delete()

    for email in context.cleanup_users["email"]:
        User.objects.filter(email=email).delete()

    for telegram_auth in TelegramAuth.objects.all():
        if telegram_auth.id not in context.telegram_auth_existing_ids:
            telegram_auth.delete()


def submit_registration_form(context):
    """Отправляет POST-запрос с регистрационными данными."""

    context.users_count_before = User.objects.count()

    context.response = context.client.post(
        reverse("registration"),
        data=context.registration_data,
    )