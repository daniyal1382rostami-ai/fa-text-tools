import pytest

from fa_text_tools import is_valid_iranian_mobile, normalize_iranian_mobile

VALID = [
    "09123456789",
    "9123456789",
    "+989123456789",
    "00989123456789",
    "989123456789",
    "0912 345 6789",
    "0912-345-6789",
    "(0912) 345.6789",
    "۰۹۱۲۳۴۵۶۷۸۹",
    "+۹۸۹۱۲۳۴۵۶۷۸۹",
]

INVALID = [
    "",
    "02122334455",       # Tehran landline
    "0912345678",        # too short
    "091234567890",      # too long
    "+98912345678",      # too short
    "+14155552671",      # not Iran
    "08123456789",       # does not start with 9 nationally
    "abcdefghijk",
    "0912-345-678a",
]


@pytest.mark.parametrize("number", VALID)
def test_valid_numbers_normalize(number):
    assert is_valid_iranian_mobile(number) is True
    assert normalize_iranian_mobile(number) == "+989123456789"


@pytest.mark.parametrize("number", INVALID)
def test_invalid_numbers(number):
    assert is_valid_iranian_mobile(number) is False
    with pytest.raises(ValueError):
        normalize_iranian_mobile(number)


def test_non_string_is_invalid_not_exception():
    assert is_valid_iranian_mobile(None) is False  # type: ignore[arg-type]
    assert is_valid_iranian_mobile(9123456789) is False  # type: ignore[arg-type]
