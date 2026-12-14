from behave import given, when, then
from django.urls import reverse
from django.contrib.auth import get_user_model
from features.fixtures.users import (
    VALID_USER,
    EXISTING_USERNAME_USER,
    EXISTING_EMAIL_USER,
    MISMATCH_PASSWORD,
)

User = get_user_model()


@given("пользователь находится на странице регистрации")
def step_open_registration_page(context):
    context.response = context.client.get(reverse("registration"))
    assert context.response.status_code == 200


@when("пользователь вводит корректные регистрационные данные")
def step_enter_valid_registration_data(context):
    context.registration_data = VALID_USER.copy()

    username = context.registration_data["username"]

    # Добавляем пользователя в список последующей очистки
    context.cleanup_users["username"].add(username)

    # Удаляем остатки предыдущего запуска
    User.objects.filter(username=username).delete()

    # Отправляем регистрационную форму
    context.submit_registration_form(context)
    print("форма регистрации:", context.registration_data)


@then("новый пользователь успешно создаётся")
def step_user_created(context):
    username = context.registration_data["username"]
    user = User.objects.filter(username=username).first()
    print("создан новый пользователь:", username)

    assert user.email == context.registration_data["email"]
    context.created_user = user


@then("пользователь автоматически авторизуется")
def step_user_authenticated(context):
    session = context.client.session
    assert "_auth_user_id" in session, "Пользователь не авторизован в сессии"
    assert session["_auth_user_id"] == str(context.created_user.pk)


@then("пользователь перенаправляется на главную страницу")
def step_redirect_home(context):
    assert context.response.status_code == 302, (
        f"Ожидался редирект 302, получен {context.response.status_code}"
    )
    assert context.response.url == reverse("home")


@then("отображаются пункты меню авторизованного пользователя с ссылками")
def step_authenticated_navbar(context):
    # Получаем главную страницу после регистрации
    response = context.client.get(reverse("home"))

    assert response.status_code == 200

    # Проверяем наличие пунктов меню
    assert "Выйти" in response.content.decode()
    assert reverse("logout") in response.content.decode()

    assert "Корзина" in response.content.decode()
    assert reverse("user_basket") in response.content.decode()

    assert "История" in response.content.decode()
    assert reverse("history_pdf") in response.content.decode()

    assert "Telegram" in response.content.decode()
    assert reverse("telegram_link_start") in response.content.decode()


@then("отображаются цены товаров")
def step_product_prices(context):
    response = context.client.get(reverse("home"))

    assert response.status_code == 200

    content = response.content.decode()

    # Проверяем, что товары отображаются с ценами
    assert "грн" in content


@then("отображаются кнопки добавления товаров в корзину")
def step_add_to_cart_visible(context):
    response = context.client.get(reverse("home"))

    assert response.status_code == 200

    content = response.content.decode()

    assert "Добавить в корзину" in content


@when("пользователь нажимает кнопку выхода")
def step_logout(context):
    context.response = context.client.get(reverse("logout"))


@then("пользователь больше не авторизован")
def step_user_logged_out(context):
    session = context.client.session

    assert "_auth_user_id" not in session


@then("кнопки добавления товаров в корзину не отображаются")
def step_cart_button_hidden(context):
    response = context.client.get(reverse("home"))

    assert response.status_code == 200

    content = response.content.decode()

    assert "Добавить корзину" not in content


@given("пользователь с таким username уже существует")
def step_existing_username(context):
    context.existing_user_data = EXISTING_USERNAME_USER.copy()

    username = context.existing_user_data["username"]

    # Добавляем username в список последующей очистки
    context.cleanup_users["username"].add(username)

    # Удаляем остатки предыдущего запуска
    User.objects.filter(username=username).delete()

    # Создаём существующего пользователя
    context.existing_user = User.objects.create_user(
        username=username,
        email=context.existing_user_data["email"],
        password=context.existing_user_data["password1"],
    )


@when("пользователь отправляет форму регистрации с существующим username")
def step_submit_existing_username(context):
    context.registration_data = EXISTING_USERNAME_USER.copy()

    context.submit_registration_form(context)


@then("пользователь с таким username не создаётся")
def step_user_not_created(context):
    username = context.registration_data["username"]
    print("username:", username)
    users_count = User.objects.filter(username=username).count()
    print(users_count)
    assert users_count == 1, (
        f"Ожидался один пользователь с username '{username}', найдено: {users_count}"
    )


@then("отображается ошибка о существующем username")
def step_existing_username_error(context):
    form = context.response.context["form"]

    assert "username" in form.errors
    print("Ошибка поля username:", form.errors.get("username"))


@given("пользователь с таким email уже существует")
def step_existing_email(context):
    context.existing_email_data = EXISTING_EMAIL_USER.copy()

    email = context.existing_email_data["email"]

    # Добавляем email в список последующей очистки
    context.cleanup_users["email"].add(email)

    # Удаляем остатки предыдущего запуска
    User.objects.filter(email=email).delete()

    # Создаём существующего пользователя
    context.existing_user = User.objects.create_user(
        username=context.existing_email_data["username"],
        email=email,
        password=context.existing_email_data["password1"],
    )


@when("пользователь вводит регистрационные данные с занятым email")
def step_submit_existing_email(context):
    context.registration_data = EXISTING_EMAIL_USER.copy()

    context.submit_registration_form(context)


@then("пользователь с таким email не создаётся")
def step_user_email_not_created(context):
    email = context.registration_data["email"]

    users_count = User.objects.filter(email=email).count()
    print(email)
    assert users_count == 1, (
        f"Ожидался один пользователь с email '{email}', найдено: {users_count}"
    )


@then("отображается ошибка о том, что email уже занят")
def step_existing_email_error(context):
    form = context.response.context["form"]

    assert "email" in form.errors
    print("Ошибка поля email:", form.errors.get("email"))


@when("пользователь отправляет форму с несовпадающими паролями")
def step_mismatch_password(context):
    context.response = context.client.post(
        reverse("registration"), data=MISMATCH_PASSWORD
    )


@then("пользователь видит ошибку о несовпадении паролей")
def step_check_password_error(context):
    form = context.response.context["form"]

    assert "password2" in form.errors
    assert form.errors.get("password2")
    print("Ошибка поля passwords:", form.errors.get("password2"))


@then("пользователь не зарегистрирован")
def step_user_not_registered(context):
    assert not User.objects.filter(username=MISMATCH_PASSWORD["username"]).exists()
