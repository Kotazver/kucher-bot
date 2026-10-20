import json

with open("src/config/i18n.json", encoding="utf8") as file:
    translations = json.load(file)


def translate(key: str, language: str) -> str:
    if translations.get(key):
        if translations[key].get(language):
            return translations[key][language]
        else:
            return translations[key]["en"]
    else:
        return key
