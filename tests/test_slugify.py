import pytest

from fa_text_tools import slugify_fa


def test_basic_transliteration():
    assert slugify_fa("سلام دنیا") == "slam-dnya"


def test_punctuation_removed():
    assert slugify_fa("سلام، دنیا!") == "slam-dnya"
    assert slugify_fa("...سلام...") == "slam"


def test_arabic_characters_normalized_first():
    assert slugify_fa("يك كتاب") == "yk-ktab"


def test_digits_become_ascii():
    assert slugify_fa("کتاب ۱۲۳") == "ktab-123"
    assert slugify_fa("نسخه 2") == "nskhh-2"


def test_latin_text_lowercased():
    assert slugify_fa("Hello World") == "hello-world"


def test_keep_persian():
    assert slugify_fa("سلام دنیا!", transliterate=False) == "سلام-دنیا"
    assert slugify_fa("کتاب 123", transliterate=False) == "کتاب-۱۲۳"


def test_zwnj_is_word_boundary():
    assert slugify_fa("می‌خواهم", transliterate=False) == "می-خواهم"


def test_custom_separator():
    assert slugify_fa("سلام دنیا", separator="_") == "slam_dnya"


def test_max_length():
    assert slugify_fa("سلام دنیا", max_length=4) == "slam"
    # Truncation must not leave a trailing separator.
    assert slugify_fa("سلام دنیا", max_length=5) == "slam"


def test_empty_result():
    assert slugify_fa("") == ""
    assert slugify_fa("!!!") == ""


def test_invalid_arguments():
    with pytest.raises(TypeError):
        slugify_fa(None)  # type: ignore[arg-type]
    with pytest.raises(ValueError):
        slugify_fa("سلام", max_length=-1)
