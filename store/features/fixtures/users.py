PASSWORD = "anton1987@"
PASSWORD_INCORRECT = 'anton1987!'

EXISTING_USER = {
    "username": "anton",
    "email": "novikov1987@gmail.com",
    "password1": PASSWORD,
}

VALID_USER = {
    "username": "anton",
    "email": "novikov1987@gmail.com",
    "password1": PASSWORD,
    "password2": PASSWORD,
    "remember_me": True,
}

EXISTING_USERNAME_USER = {
    "username": "anton",
    "email": "another@example.com",
    "password1": PASSWORD,
    "password2": PASSWORD,
}

EXISTING_EMAIL_USER = {
    "username": "another_user",
    "email": "novikov1987@gmail.com",
    "password1": PASSWORD,
    "password2": PASSWORD,
}

MISMATCH_PASSWORD = {
"username": "anton",
    "email": "novikov1987@gmail.com",
    "password1": PASSWORD,
    "password2": PASSWORD_INCORRECT,
    "remember_me": True,
}