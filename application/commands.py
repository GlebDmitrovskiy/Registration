from registration import Registration
from error import RegistrationError
from check_password_and_login import Verification
from enter_account import Auth

while True:
    commands = input("Введите команду: ")

    if commands.lower() == "вход":
        auth = Auth()
        name_to_enter = input("Введите имя аккаунта к которому хотите войти: ")
        password_to_enter = input("Введите пароль от аккаунта к которому хотите войти: ")
        auth.authorization(name_to_enter, password_to_enter)

    if commands.lower() == "создать":
        name_user = input("Введите имя: ")
        password_user = input("Введите пароль: ")
        check = Verification(name_user, password_user)
        registration = Registration(name_user, password_user)
        check.check_name()
        check.check_password()
        registration.create_user()
        if not registration.create_user():
            raise RegistrationError("Регистрация не прошла")
    if commands.lower() == "выход":
        break
