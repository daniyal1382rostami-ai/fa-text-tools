"""Validation and normalization of Iranian mobile numbers.

Accepted input forms (Persian/Arabic digits and separators such as spaces,
dashes, and parentheses are tolerated)::

    09123456789
    9123456789
    +989123456789
    00989123456789
    989123456789

The canonical output is the E.164-style ``+98`` form: ``+989123456789``.

Note: this checks the *shape* of the number only. It cannot tell whether a
number is actually assigned, active, or belongs to a particular operator.
"""

from __future__ import annotations

import re

from .digits import to_english_digits

_SEPARATORS_RE = re.compile(r"[\s\-().]+")
# National significant number of an Iranian mobile: 10 digits starting with 9.
_NSN_RE = re.compile(r"^9\d{9}$")


def _national_number(raw: str) -> str | None:
    """Extract the 10-digit national number, or None if not a valid mobile."""
    if not isinstance(raw, str):
        return None
    cleaned = _SEPARATORS_RE.sub("", to_english_digits(raw.strip()))

    if cleaned.startswith("+"):
        if not cleaned.startswith("+98"):
            return None
        national = cleaned[3:]
    elif cleaned.startswith("0098"):
        national = cleaned[4:]
    elif cleaned.startswith("98") and len(cleaned) == 12:
        national = cleaned[2:]
    elif cleaned.startswith("0"):
        national = cleaned[1:]
    else:
        national = cleaned

    return national if _NSN_RE.match(national) else None


def is_valid_iranian_mobile(number: str) -> bool:
    """Return True if *number* looks like an Iranian mobile number.

    >>> is_valid_iranian_mobile("۰۹۱۲ ۳۴۵ ۶۷۸۹")
    True
    >>> is_valid_iranian_mobile("02122334455")  # Tehran landline
    False
    """
    return _national_number(number) is not None


def normalize_iranian_mobile(number: str) -> str:
    """Return *number* normalized to ``+98`` international format.

    >>> normalize_iranian_mobile("0912-345-6789")
    '+989123456789'

    Raises:
        ValueError: If the number is not a valid Iranian mobile number.
    """
    national = _national_number(number)
    if national is None:
        raise ValueError(f"not a valid Iranian mobile number: {number!r}")
    return "+98" + national
