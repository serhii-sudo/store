Feature: Google OAuth 2

   Background:
    Given пользователь находится на странице регистрации

  @negative
  Scenario: Google OAuth без флага Remember Me
    When пользователь нажимает кнопку входа через Google без флага Remember Me
    Then пользователь перенаправляется на Google OAuth
    And Google OAuth обрабатывает Remember Me
    And сессия завершается при закрытии браузера

  @positive
  Scenario: Google OAuth с включённым флагом Remember Me
    When пользователь нажимает кнопку входа через Google с флагом Remember Me
    And Google OAuth обрабатывает Remember Me
    Then срок действия сессии составляет 30 дней

  @positive
  Scenario: After Google authorization
    When пользователь успешно авторизуется через Google
    Then главная страница полностью отображается для авторизованного пользователя






