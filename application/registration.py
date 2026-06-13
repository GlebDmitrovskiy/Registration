from Json.json_module import JsonModule
from application.check_password_and_login import Verification
from error import RegistrationError


# Напишите класс, который реализовывает регистрацию пользователя с проверками по требованиям
# Где хранить пользователей, решать вам, но при каждом запуске программы, она должна помнить предыдущшие состояния
#
# Требования:
# Имя пользователя должно быть уникальным и содержать в себе от 5 до 20 символов на английском языке
# Пароль должен быть от 5 до 40 символов включительно
# Класс должен уметь зарегистрировать пользователя, записать его, и дать ему возможность войти в свой аккаунт
# При входе в аккаунт пользователь должен ввести логин и пароль, и выйдет надпись "Успех" либо "Соси"
json = JsonModule
class Registration:
    def __init__(self, name: str, password: str):
        self.name = name
        self.password = password

    def create_user(self):
        try:
            data = json.json_load()
            data.append(json.model(self.name, self.password))
            json.json_dump(data)
            return True
        except Exception as e:
            print(f"Ошибка сохранения пользователя {e}")
            return False





