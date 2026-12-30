import datetime

import pytest

from fa_text_tools import (
    format_jalali_date,
    gregorian_to_jalali,
    is_leap_jalali_year,
    jalali_month_days,
    jalali_to_gregorian,
)

# Independently known Gregorian <-> Jalali correspondences.
KNOWN = [
    ((2024, 3, 20), (1403, 1, 1)),    # Nowruz 1403
    ((2023, 3, 21), (1402, 1, 1)),    # Nowruz 1402
    ((2025, 3, 21), (1404, 1, 1)),    # Nowruz 1404 (1403 was a leap year)
    ((1979, 2, 11), (1357, 11, 22)),
    ((2000, 1, 1), (1378, 10, 11)),
    ((2024, 12, 30), (1403, 10, 10)),
    ((2024, 3, 19), (1402, 12, 29)),  # last day of 1402 (not leap)
    ((2025, 3, 20), (1403, 12, 30)),  # last day of 1403 (leap)
]


@pytest.mark.parametrize(("gregorian", "jalali"), KNOWN)
def test_known_dates(gregorian, jalali):
    assert gregorian_to_jalali(*gregorian) == jalali
    assert jalali_to_gregorian(*jalali) == datetime.date(*gregorian)


def test_round_trip_over_a_year():
    start = datetime.date(2024, 1, 1)
    for offset in range(366):  # 2024 is a Gregorian leap year
        day = start + datetime.timedelta(days=offset)
        jy, jm, jd = gregorian_to_jalali(day.year, day.month, day.day)
        assert jalali_to_gregorian(jy, jm, jd) == day


def test_leap_years():
    assert is_leap_jalali_year(1403) is True
    assert is_leap_jalali_year(1399) is True
    assert is_leap_jalali_year(1402) is False
    assert is_leap_jalali_year(1404) is False


def test_month_days():
    assert jalali_month_days(1403, 1) == 31
    assert jalali_month_days(1403, 6) == 31
    assert jalali_month_days(1403, 7) == 30
    assert jalali_month_days(1403, 11) == 30
    assert jalali_month_days(1403, 12) == 30  # leap year
    assert jalali_month_days(1402, 12) == 29
    with pytest.raises(ValueError):
        jalali_month_days(1403, 13)


def test_invalid_dates_raise():
    with pytest.raises(ValueError):
        gregorian_to_jalali(2023, 2, 29)  # not a Gregorian leap year
    with pytest.raises(ValueError):
        jalali_to_gregorian(1402, 12, 30)  # Esfand 1402 has 29 days
    with pytest.raises(ValueError):
        jalali_to_gregorian(1403, 13, 1)


def test_format():
    day = datetime.date(2024, 3, 20)
    assert format_jalali_date(day) == "1 فروردین 1403"
    assert format_jalali_date(day, persian_digits=True) == "۱ فروردین ۱۴۰۳"
    # 20 March 2024 was a Wednesday.
    assert format_jalali_date(day, with_weekday=True) == "چهارشنبه 1 فروردین 1403"
