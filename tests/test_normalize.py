import pytest

from fa_text_tools import normalize_text


def test_arabic_yeh_and_kaf_become_persian():
    assert normalize_text("يك كتاب") == "یک کتاب"


def test_teh_marbuta_and_alef_forms():
    assert normalize_text("مدرسة") == "مدرسه"
    assert normalize_text("أحمد إبراهيم") == "احمد ابراهیم"


def test_diacritics_removed_by_default():
    assert normalize_text("کِتابِ خوب") == "کتاب خوب"


def test_diacritics_can_be_kept():
    assert normalize_text("کِتاب", remove_diacritics=False) == "کِتاب"


def test_tatweel_removed_by_default():
    assert normalize_text("کتـــاب") == "کتاب"


def test_tatweel_can_be_kept():
    assert normalize_text("کتـاب", remove_tatweel=False) == "کتـاب"


def test_spaces_collapsed():
    assert normalize_text("سلام    دنیا") == "سلام دنیا"
    assert normalize_text("سلام\u00a0دنیا") == "سلام دنیا"


def test_spaces_around_zwnj_removed():
    assert normalize_text("می‌ خواهم") == "می‌خواهم"
    assert normalize_text("نیم ‌فاصله") == "نیم‌فاصله"


def test_zwnj_preserved():
    assert "\u200c" in normalize_text("می‌خواهم")


def test_empty_and_plain_text_unchanged():
    assert normalize_text("") == ""
    assert normalize_text("hello 123") == "hello 123"


def test_non_string_raises():
    with pytest.raises(TypeError):
        normalize_text(123)  # type: ignore[arg-type]
