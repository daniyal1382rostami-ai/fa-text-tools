"""Persian number-to-words conversion for integers."""

from __future__ import annotations

_ONES = ["", "یک", "دو", "سه", "چهار", "پنج", "شش", "هفت", "هشت", "نه"]
_TEENS = [
    "ده", "یازده", "دوازده", "سیزده", "چهارده",
    "پانزده", "شانزده", "هفده", "هجده", "نوزده",
]
_TENS = ["", "", "بیست", "سی", "چهل", "پنجاه", "شصت", "هفتاد", "هشتاد", "نود"]
_HUNDREDS = [
    "", "صد", "دویست", "سیصد", "چهارصد",
    "پانصد", "ششصد", "هفتصد", "هشتصد", "نهصد",
]
# Scale words for groups of three digits, smallest first.
_SCALES = ["", "هزار", "میلیون", "میلیارد"]

#: Largest absolute value supported (999,999,999,999 — just under a trillion).
MAX_VALUE = 999_999_999_999


def _three_digit_words(value: int) -> str:
    """Words for a number in 1..999."""
    parts: list[str] = []
    hundreds, remainder = divmod(value, 100)
    if hundreds:
        parts.append(_HUNDREDS[hundreds])
    if remainder >= 20:
        tens, ones = divmod(remainder, 10)
        parts.append(_TENS[tens])
        if ones:
            parts.append(_ONES[ones])
    elif remainder >= 10:
        parts.append(_TEENS[remainder - 10])
    elif remainder:
        parts.append(_ONES[remainder])
    return " و ".join(parts)


def number_to_words_fa(value: int) -> str:
    """Return the Persian words for an integer.

    Supports absolute values up to 999,999,999,999 (hundreds of billions).

    Examples:
        >>> number_to_words_fa(0)
        'صفر'
        >>> number_to_words_fa(123)
        'صد و بیست و سه'
        >>> number_to_words_fa(1403)
        'یک هزار و چهارصد و سه'
        >>> number_to_words_fa(-42)
        'منفی چهل و دو'

    Raises:
        TypeError: If *value* is not an ``int`` (``bool`` is rejected too).
        ValueError: If the absolute value exceeds :data:`MAX_VALUE`.
    """
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"expected int, got {type(value).__name__}")
    if abs(value) > MAX_VALUE:
        raise ValueError(f"absolute value must be <= {MAX_VALUE}, got {value}")
    if value == 0:
        return "صفر"
    if value < 0:
        return "منفی " + number_to_words_fa(-value)

    groups: list[tuple[int, int]] = []  # (group value, scale index)
    remaining, scale = value, 0
    while remaining:
        remaining, group = divmod(remaining, 1000)
        if group:
            groups.append((group, scale))
        scale += 1

    parts: list[str] = []
    for group, scale in reversed(groups):
        words = _three_digit_words(group)
        if scale:
            words = f"{words} {_SCALES[scale]}"
        parts.append(words)
    return " و ".join(parts)
