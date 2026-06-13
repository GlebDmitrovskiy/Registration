
from Json.json_module import JsonModule
json = JsonModule
class Auth:
    @staticmethod
    def authorization(name_enter: str, password_enter: str):
        users = json.json_load()
        for user in users:
            if name_enter == user.get("name") and password_enter == user.get("password"):
                print("Успех")
                return
        print("Соси вялую шмоньку пидор ты не достоен жаркого пениса")
        return