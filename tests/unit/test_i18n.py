from src.services.i18n import translate


def test_translate():
    assert translate("greeting", "en") == "Hello!"
    assert translate("greeting", "uk") == "Привіт!"
    assert translate("greeting", "unknown") == "Hello!"
    assert translate("missing_key", "en") == "missing_key"