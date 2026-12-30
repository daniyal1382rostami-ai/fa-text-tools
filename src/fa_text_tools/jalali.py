"""Gregorian <-> Jalali (Persian) calendar conversion and formatting.

Implemented with the well-known arithmetic algorithm based on the
33-year-cycle break points of the Jalali calendar (the same approach used
by the ``jalaali`` family of libraries), so no external dependency is
needed. Valid for Jalali years from -61 to 3177, which covers any
realistic application date.

Conversion is verified in the test suite against known dates, e.g.
20 March 2024 == 1 Farvardin 1403.
"""

from __future__ import annotations

import datetime

from .digits import to_persian_digits

MONTH_NAMES = [
    "فروردین", "اردیبهشت", "خرداد", "تیر", "مرداد", "شهریور",
    "مهر", "آبان", "آذر", "دی", "بهمن", "اسفند",
]
# Monday-first, matching datetime.date.weekday().
WEEKDAY_NAMES = [
    "دوشنبه", "سه‌شنبه", "چهارشنبه", "پنجشنبه", "جمعه", "شنبه", "یکشنبه",
]

_BREAKS = [
    -61, 9, 38, 199, 426, 686, 756, 818, 1111, 1181,
    1210, 1635, 2060, 2097, 2192, 2262, 2324, 2394, 2456, 3178,
]


def _div(a: int, b: int) -> int:
    """Integer division truncated toward zero (as in the reference algorithm)."""
    return abs(a) // abs(b) if (a < 0) == (b < 0) else -(abs(a) // abs(b))


def _mod(a: int, b: int) -> int:
    return a - _div(a, b) * b


def _jal_cal(jy: int) -> tuple[int, int, int]:
    """Return (leap indicator, Gregorian year, March day of 1 Farvardin).

    ``leap == 0`` means *jy* is a leap year.
    """
    if jy < _BREAKS[0] or jy >= _BREAKS[-1]:
        raise ValueError(f"Jalali year out of supported range: {jy}")
    gy = jy + 621
    leap_j = -14
    jp = _BREAKS[0]
    jump = 0
    for jm in _BREAKS[1:]:
        jump = jm - jp
        if jy < jm:
            break
        leap_j += _div(jump, 33) * 8 + _div(_mod(jump, 33), 4)
        jp = jm
    n = jy - jp
    leap_j += _div(n, 33) * 8 + _div(_mod(n, 33) + 3, 4)
    if _mod(jump, 33) == 4 and jump - n == 4:
        leap_j += 1
    leap_g = _div(gy, 4) - _div((_div(gy, 100) + 1) * 3, 4) - 150
    march = 20 + leap_j - leap_g
    if jump - n < 6:
        n = n - jump + _div(jump + 4, 33) * 33
    leap = _mod(_mod(n + 1, 33) - 1, 4)
    if leap == -1:
        leap = 4
    return leap, gy, march


def _gregorian_to_jdn(gy: int, gm: int, gd: int) -> int:
    d = (
        _div((gy + _div(gm - 8, 6) + 100100) * 1461, 4)
        + _div(153 * _mod(gm + 9, 12) + 2, 5)
        + gd
        - 34840408
    )
    return d - _div(_div(gy + 100100 + _div(gm - 8, 6), 100) * 3, 4) + 752


def _jdn_to_gregorian(jdn: int) -> tuple[int, int, int]:
    j = 4 * jdn + 139361631
    j += _div(_div(4 * jdn + 183187720, 146097) * 3, 4) * 4 - 3908
    i = _div(_mod(j, 1461), 4) * 5 + 308
    gd = _div(_mod(i, 153), 5) + 1
    gm = _mod(_div(i, 153), 12) + 1
    gy = _div(j, 1461) - 100100 + _div(8 - gm, 6)
    return gy, gm, gd


def _jalali_to_jdn(jy: int, jm: int, jd: int) -> int:
    _, gy, march = _jal_cal(jy)
    return _gregorian_to_jdn(gy, 3, march) + (jm - 1) * 31 - _div(jm, 7) * (jm - 7) + jd - 1


def _jdn_to_jalali(jdn: int) -> tuple[int, int, int]:
    gy = _jdn_to_gregorian(jdn)[0]
    jy = gy - 621
    leap, _, march = _jal_cal(jy)
    k = jdn - _gregorian_to_jdn(gy, 3, march)
    if k >= 0:
        if k <= 185:
            return jy, 1 + _div(k, 31), _mod(k, 31) + 1
        k -= 186
    else:
        jy -= 1
        k += 179
        if leap == 1:
            k += 1
    return jy, 7 + _div(k, 30), _mod(k, 30) + 1


def is_leap_jalali_year(year: int) -> bool:
    """Return True if the Jalali *year* is a leap year (Esfand has 30 days).

    >>> is_leap_jalali_year(1403)
    True
    >>> is_leap_jalali_year(1402)
    False
    """
    return _jal_cal(year)[0] == 0


def jalali_month_days(year: int, month: int) -> int:
    """Return the number of days in a Jalali month."""
    if not 1 <= month <= 12:
        raise ValueError(f"month must be in 1..12, got {month}")
    if month <= 6:
        return 31
    if month <= 11:
        return 30
    return 30 if is_leap_jalali_year(year) else 29


def gregorian_to_jalali(year: int, month: int, day: int) -> tuple[int, int, int]:
    """Convert a Gregorian date to a ``(year, month, day)`` Jalali tuple.

    >>> gregorian_to_jalali(2024, 3, 20)
    (1403, 1, 1)
    """
    # datetime.date validates the Gregorian date for us.
    datetime.date(year, month, day)
    return _jdn_to_jalali(_gregorian_to_jdn(year, month, day))


def jalali_to_gregorian(year: int, month: int, day: int) -> datetime.date:
    """Convert a Jalali date to a :class:`datetime.date`.

    >>> jalali_to_gregorian(1403, 1, 1)
    datetime.date(2024, 3, 20)
    """
    if not 1 <= day <= jalali_month_days(year, month):
        raise ValueError(f"invalid Jalali date: {year}-{month}-{day}")
    gy, gm, gd = _jdn_to_gregorian(_jalali_to_jdn(year, month, day))
    return datetime.date(gy, gm, gd)


def format_jalali_date(
    value: datetime.date,
    *,
    persian_digits: bool = False,
    with_weekday: bool = False,
) -> str:
    """Format a Gregorian :class:`datetime.date` as a Jalali date string.

    >>> format_jalali_date(datetime.date(2024, 3, 20))
    '1 فروردین 1403'
    >>> format_jalali_date(datetime.date(2024, 3, 20), persian_digits=True)
    '۱ فروردین ۱۴۰۳'
    """
    jy, jm, jd = gregorian_to_jalali(value.year, value.month, value.day)
    text = f"{jd} {MONTH_NAMES[jm - 1]} {jy}"
    if with_weekday:
        text = f"{WEEKDAY_NAMES[value.weekday()]} {text}"
    return to_persian_digits(text) if persian_digits else text
