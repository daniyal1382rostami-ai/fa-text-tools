"""Conversion between English, Persian, and Arabic-Indic digits."""

from __future__ import annotations

_ENGLISH = "0123456789"
_PERSIAN = "۰۱۲۳۴۵۶۷۸۹"  # U+06F0..U+06F9 (Extended Arabic-Indic)
_ARABIC = "٠١٢٣٤٥٦٧٨٩"  # U+0660..U+0669 (Arabic-Indic)

_TO_ENGLISH = str.maketrans(_PERSIAN + _ARABIC, _ENGLISH + _ENGLISH)
_TO_PERSIAN = str.maketrans(_ENGLISH + _ARABIC, _PERSIAN + _PERSIAN)
_TO_ARABIC = str.maketrans(_ENGLISH + _PERSIAN, _ARABIC + _ARABIC)


def to_english_digits(text: str) -> str:
    """Convert Persian and Arabic-Indic digits in *text* to ASCII digits.

    >>> to_english_digits("سال ۱۴۰۳ و ١٤٤٥")
    'سال 1403 و 1445'
    """
    return _check(text).translate(_TO_ENGLISH)


def to_persian_digits(text: str) -> str:
    """Convert ASCII and Arabic-Indic digits in *text* to Persian digits.

    >>> to_persian_digits("سال 1403")
    'سال ۱۴۰۳'
    """
    return _check(text).translate(_TO_PERSIAN)


def to_arabic_digits(text: str) -> str:
    """Convert ASCII and Persian digits in *text* to Arabic-Indic digits.

    >>> to_arabic_digits("1403")
    '١٤٠٣'
    """
    return _check(text).translate(_TO_ARABIC)


def _check(text: str) -> str:
    if not isinstance(text, str):
        raise TypeError(f"expected str, got {type(text).__name__}")
    return text
