"""fa-text-tools: small, dependency-free Persian text utilities.

Quick start::

    >>> from fa_text_tools import normalize_text, slugify_fa, number_to_words_fa
    >>> normalize_text("يك كتابِ خوب")
    'یک کتاب خوب'
    >>> slugify_fa("سلام دنیا")
    'slam-dnya'
    >>> number_to_words_fa(1403)
    'یک هزار و چهارصد و سه'
"""

from .digits import to_arabic_digits, to_english_digits, to_persian_digits
from .jalali import (
    format_jalali_date,
    gregorian_to_jalali,
    is_leap_jalali_year,
    jalali_month_days,
    jalali_to_gregorian,
)
from .normalize import normalize_text
from .numbers import number_to_words_fa
from .phone import is_valid_iranian_mobile, normalize_iranian_mobile
from .slugify import slugify_fa

__version__ = "0.1.0"

__all__ = [
    "__version__",
    "format_jalali_date",
    "gregorian_to_jalali",
    "is_leap_jalali_year",
    "is_valid_iranian_mobile",
    "jalali_month_days",
    "jalali_to_gregorian",
    "normalize_iranian_mobile",
    "normalize_text",
    "number_to_words_fa",
    "slugify_fa",
    "to_arabic_digits",
    "to_english_digits",
    "to_persian_digits",
]
