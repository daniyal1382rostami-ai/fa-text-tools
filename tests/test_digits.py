import pytest

from fa_text_tools import to_arabic_digits, to_english_digits, to_persian_digits


def test_persian_to_english():
    assert to_english_digits("۰۱۲۳۴۵۶۷۸۹") == "0123456789"


def test_arabic_to_english():
    assert to_english_digits("٠١٢٣٤٥٦٧٨٩") == "0123456789"


def test_mixed_to_english():
    assert to_english_digits("سال ۱۴۰۳ و ١٤٤٥") == "سال 1403 و 1445"


def test_english_to_persian():
    assert to_persian_digits("1403") == "۱۴۰۳"


def test_arabic_to_persian():
    assert to_persian_digits("١٤٠٣") == "۱۴۰۳"


def test_to_arabic():
    assert to_arabic_digits("1403") == "١٤٠٣"
    assert to_arabic_digits("۱۴۰۳") == "١٤٠٣"


def test_non_digits_untouched():
    assert to_persian_digits("abc-xyz") == "abc-xyz"
    assert to_english_digits("") == ""


def test_round_trip():
    assert to_english_digits(to_persian_digits("09123456789")) == "09123456789"


@pytest.mark.parametrize("func", [to_english_digits, to_persian_digits, to_arabic_digits])
def test_non_string_raises(func):
    with pytest.raises(TypeError):
        func(42)
