from Json.json_module import JsonModule
from error import NameError, PasswordError


class Verification:
    def __init__(self, name: str, password: str):
        self.name = name
        self.password = password

    def check_name(self):
        json = JsonModule
        users = json.json_load()
        all_letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890!,`'"
        for letter in self.name:
            if letter not in all_letters:
                raise NameError("Имя должно быть на английском языке")
        if len(self.name) < 5:
            raise NameError("Длина имени меньше 5 символов")
        elif 20 < len(self.name):
            raise NameError("Длина имени больше 20 символов")
        for user in users:
            if self.name.lower() == user.get("name"):
                raise NameError("Имя уже существует")

    def check_password(self):
        json = JsonModule
        users = json.json_load()
        if 40 < len(self.password):
            raise PasswordError("Длина пароля больше 40 символов")
        elif len(self.password) < 5:
            raise PasswordError("Длина пароля меньше 5 символов")
        for user in users:
            if self.password.lower() == user.get("password"):
                raise PasswordError("Такой пароль уже существует")
