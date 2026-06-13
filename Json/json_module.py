import json


class JsonModule:

    @staticmethod
    def model(name, password):
        model = {
            "name": name,
            "password": password
        }
        return model

    @staticmethod
    def json_load():
        with open("../users.json", "r", encoding="utf-8") as f:
            return json.load(f)

    @staticmethod
    def json_dump(data):
        with open("../users.json", "w", encoding="utf-8") as f:
            json.dump(data, f, indent=3)
