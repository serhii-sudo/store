Feature: Google OAuth 2

  @negative
  Scenario: Google OAuth без флага Remember Me
    When пользователь нажимает кнопку входа через Google без флага Remember Me
    Then пользователь перенаправляется на Google OAuth
    And срок действия сессии составляет 14 дней

  @positive
  Scenario: Google OAuth с флагом Remember Me
    When пользователь нажимает кнопку входа через Google с флагом Remember Me
    And Google OAuth обрабатывает Remember Me
    And срок действия сессии составляет 30 дней

