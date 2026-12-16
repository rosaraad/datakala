
from app.services.preprocessing import preprocess_text


def test_strip_whitespace():
    text = "  گوشی سامسونگ  "
    result = preprocess_text(text)

    assert result == "گوشی سامسونگ"


def test_normalize_arabic_characters():
    text = "علي كمال"
    result = preprocess_text(text)

    assert result == "علی کمال"


def test_remove_extra_spaces():
    text = "گوشی    سامسونگ     مدل    A55"
    result = preprocess_text(text)

    assert result == "گوشی سامسونگ مدل A55"


def test_normalize_all_at_once():
    text = "  علي   كمال   خريده‌ام  "
    result = preprocess_text(text)

    assert result == "علی کمال خریده‌ام"


def test_empty_string():
    text = ""
    result = preprocess_text(text)

    assert result == ""


def test_only_whitespace():
    text = "     "
    result = preprocess_text(text)

    assert result == ""


def test_preserve_normal_text():
    text = "گوشی سامسونگ مدل A55"
    result = preprocess_text(text)

    assert result == text
