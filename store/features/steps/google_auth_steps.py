from types import SimpleNamespace

from behave import when, then, step
from django.contrib.auth import get_user_model
from django.urls import reverse
from social_django.models import UserSocialAuth

from store import settings
from user.pipeline import apply_remember_me
User = get_user_model()

@when("пользователь нажимает кнопку входа через Google без флага Remember Me")
def step_without_remember_me(context):
    context.response = context.client.post(reverse("google_login"), data={})


@then("пользователь перенаправляется на Google OAuth")
def step_google_redirect(context):
    assert context.response.status_code == 302

    expected_url = reverse("social:begin", kwargs={"backend": "google-oauth2"})

    assert context.response.url == expected_url


# @step универсальный декоратор чтобы убрать дублирование так как он будеи использоваться в 2-х сценариях
@step("Google OAuth обрабатывает Remember Me")
def step_apply_remember_me(context):
    request = context.response.wsgi_request
    strategy = SimpleNamespace(request=request)

    apply_remember_me(strategy)


@then("сессия завершается при закрытии браузера")
def step_browser_close(context):
    session = context.response.wsgi_request.session

    assert session.get_expire_at_browser_close() is True

    print("SESSION:", dict(session))
    print("EXPIRY AGE:", session.get_expiry_age())
    print("BROWSER CLOSE:", session.get_expire_at_browser_close())


@when("пользователь нажимает кнопку входа через Google с флагом Remember Me")
def step_google_login(context):
    context.response = context.client.post(
        reverse("google_login"), data={"remember_me": "on"}
    )


@then("срок действия сессии составляет 30 дней")
def step_session_30_days(context):
    session = context.response.wsgi_request.session

    assert session.get_expiry_age() == settings.REMEMBER_ME_DURATION
    assert session.get_expire_at_browser_close() is False

    print("SESSION:", dict(session))
    print("EXPIRY AGE:", session.get_expiry_age())
    print("BROWSER CLOSE:", session.get_expire_at_browser_close())

