# fa-text-tools

Small, dependency-free Persian (Farsi) text utilities for Python developers:
character normalization, digit conversion, URL slugs, number-to-words,
Iranian mobile number validation, and Jalali (Persian) calendar conversion.

## معرفی

`fa-text-tools` یک کتابخانه‌ی سبک و بدون وابستگی برای پردازش متن فارسی در
پایتون است. امکانات آن شامل یکدست‌سازی حروف فارسی و عربی (مثل تبدیل «ي» و
«ك» به «ی» و «ک»)، تبدیل ارقام فارسی و انگلیسی، ساخت اسلاگ برای نشانی‌های
وب، تبدیل عدد به حروف فارسی، اعتبارسنجی شماره موبایل ایران و تبدیل تاریخ
میلادی به شمسی است.

## Features

- **Normalization** — Arabic ي/ك/ة and friends become Persian ی/ک/ه;
  optional removal of diacritics (harakat) and tatweel; space and ZWNJ
  cleanup.
- **Digits** — convert between English (`123`), Persian (`۱۲۳`), and
  Arabic-Indic (`١٢٣`) digits.
- **Slugify** — ASCII slugs via letter-by-letter transliteration, or
  Unicode slugs that keep Persian letters.
- **Number to words** — integers up to hundreds of billions, including
  negatives: `123` → `صد و بیست و سه`.
- **Iranian mobile numbers** — validate and normalize to `+98` format,
  accepting Persian digits and common separators.
- **Jalali calendar** — Gregorian ⇄ Jalali conversion, leap-year checks,
  and formatting with Persian month/weekday names. No external
  dependencies.
- **CLI** — the same utilities from the command line.
- Typed (`py.typed`), Python ≥ 3.9, zero runtime dependencies.

## Installation

```bash
pip install fa-text-tools
```

Or from source:

```bash
git clone https://github.com/daniyal1382rostami-ai/fa-text-tools.git
cd fa-text-tools
pip install .
```

For development, with the test dependencies:

```bash
pip install -e ".[dev]"
python -m pytest
```

## Usage

### Normalize text

```python
from fa_text_tools import normalize_text

normalize_text("يك كتابِ خوبـــ")
# 'یک کتاب خوب'

# Keep diacritics for vocalized text:
normalize_text("کِتاب", remove_diacritics=False)
# 'کِتاب'
```

### Convert digits

```python
from fa_text_tools import to_english_digits, to_persian_digits

to_english_digits("سال ۱۴۰۳")   # 'سال 1403'
to_persian_digits("سال 1403")   # 'سال ۱۴۰۳'
```

### Slugify

Persian is written without short vowels, so transliteration is
letter-by-letter ("transliteration lite"), not phonetic:

```python
from fa_text_tools import slugify_fa

slugify_fa("سلام دنیا!")                        # 'slam-dnya'
slugify_fa("سلام دنیا!", transliterate=False)   # 'سلام-دنیا'
slugify_fa("کتاب ۱۲۳")                          # 'ktab-123'
```

### Number to words

```python
from fa_text_tools import number_to_words_fa

number_to_words_fa(0)          # 'صفر'
number_to_words_fa(123)        # 'صد و بیست و سه'
number_to_words_fa(1403)       # 'یک هزار و چهارصد و سه'
number_to_words_fa(2_500_000)  # 'دو میلیون و پانصد هزار'
number_to_words_fa(-42)        # 'منفی چهل و دو'
```

### Iranian mobile numbers

```python
from fa_text_tools import is_valid_iranian_mobile, normalize_iranian_mobile

is_valid_iranian_mobile("۰۹۱۲ ۳۴۵ ۶۷۸۹")     # True
is_valid_iranian_mobile("02122334455")        # False (landline)
normalize_iranian_mobile("0912-345-6789")     # '+989123456789'
```

This checks the shape of the number only; it cannot tell whether a number
is assigned or active.

### Jalali dates

```python
import datetime
from fa_text_tools import (
    format_jalali_date,
    gregorian_to_jalali,
    jalali_to_gregorian,
)

gregorian_to_jalali(2024, 3, 20)                 # (1403, 1, 1)
jalali_to_gregorian(1403, 1, 1)                  # datetime.date(2024, 3, 20)
format_jalali_date(datetime.date(2024, 3, 20))   # '1 فروردین 1403'
format_jalali_date(
    datetime.date(2024, 3, 20), persian_digits=True, with_weekday=True
)
# 'چهارشنبه ۱ فروردین ۱۴۰۳'
```

### Command line

```bash
fa-text-tools normalize "يك كتاب"        # یک کتاب
fa-text-tools slug "سلام دنیا"           # slam-dnya
fa-text-tools slug --keep-persian "سلام دنیا"
fa-text-tools words 123                  # صد و بیست و سه
fa-text-tools phone 09123456789          # +989123456789
fa-text-tools jalali --persian-digits 2024-03-20
```

## API reference

| Function | Description |
| --- | --- |
| `normalize_text(text, *, remove_diacritics=True, remove_tatweel=True, normalize_spaces=True)` | Canonical Persian characters and spacing |
| `to_english_digits(text)` / `to_persian_digits(text)` / `to_arabic_digits(text)` | Digit-system conversion |
| `slugify_fa(text, *, separator="-", transliterate=True, max_length=None)` | URL slug |
| `number_to_words_fa(value)` | Persian words for an integer (\|value\| ≤ 999,999,999,999) |
| `is_valid_iranian_mobile(number)` | Shape check for Iranian mobile numbers |
| `normalize_iranian_mobile(number)` | Normalize to `+98…` (raises `ValueError`) |
| `gregorian_to_jalali(year, month, day)` | Gregorian → `(jy, jm, jd)` |
| `jalali_to_gregorian(year, month, day)` | Jalali → `datetime.date` |
| `is_leap_jalali_year(year)` / `jalali_month_days(year, month)` | Calendar helpers |
| `format_jalali_date(date, *, persian_digits=False, with_weekday=False)` | Human-readable Jalali date |

## Limitations

- Slug transliteration is letter-by-letter; because short vowels are not
  written in Persian, results like `slam` for «سلام» are expected. Use
  `transliterate=False` if you prefer Persian slugs.
- Normalization is conservative character cleanup, not spell-checking or
  grammar correction.
- Phone validation is a format check, not a carrier/assignment lookup.

## Contributing

Bug reports, corrections from native speakers, and new utilities are very
welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) first.

## License

[MIT](LICENSE)
