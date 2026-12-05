from types import SimpleNamespace

from behave import when, then
from django.urls import reverse

from store import settings
from user.pipeline import apply_remember_me


@when("пользователь нажимает кнопку входа через Google без флага Remember Me")
def step_without_remember_me(context):
    context.response = context.client.post(reverse("google_login"), data={})


@then("пользователь перенаправляется на Google OAuth")
def step_google_redirect(context):
    assert context.response.status_code == 302

    expected_url = reverse("social:begin", kwargs={"backend": "google-oauth2"})

    assert context.response.url == expected_url


@then("срок действия сессии составляет 14 дней")
def step_remember_me_false(context):
    session = context.client.session
    print("SESSION:", dict(context.client.session))
    print("EXPIRY AGE:", session.get_expiry_age())
    print("BROWSER CLOSE:", session.get_expire_at_browser_close())


@when("пользователь нажимает кнопку входа через Google с флагом Remember Me")
def step_google_login(context):
    context.response = context.client.post(
        reverse("google_login"), data={"remember_me": "on"}
    )


@when("Google OAuth обрабатывает Remember Me")
def step_apply_remember_me(context):
    request = context.response.wsgi_request

    strategy = SimpleNamespace(request=request)

    apply_remember_me(strategy)


@when("срок действия сессии составляет 30 дней")
def step_session_30_days(context):
    session = context.response.wsgi_request.session

    assert session.get_expiry_age() == settings.REMEMBER_ME_DURATION
    assert session.get_expire_at_browser_close() is False

    print("SESSION:", dict(context.client.session))
    print("EXPIRY AGE:", session.get_expiry_age())
    print("BROWSER CLOSE:", session.get_expire_at_browser_close())
