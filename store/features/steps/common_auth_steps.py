from behave import then
from django.urls import reverse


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


@then("пользователь нажимает кнопку выхода")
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