"""URL slug generation for Persian text.

Persian is normally written without short vowels, so a fully accurate
transliteration from spelling alone is impossible. ``slugify_fa`` therefore
offers two honest options:

* ``transliterate=True`` (default): a letter-by-letter "transliteration
  lite" that produces an ASCII slug, e.g. ``"سلام دنیا" -> "slam-dnya"``.
  It is stable and readable enough for URLs, but it is *not* a phonetic
  transcription.
* ``transliterate=False``: keep Persian letters and digits as they are,
  producing a Unicode slug, e.g. ``"سلام دنیا" -> "سلام-دنیا"``.
"""

from __future__ import annotations

import re

from .digits import to_english_digits, to_persian_digits
from .normalize import normalize_text

# Letter-by-letter mapping. Ambiguous letters use their most common value
# in slugs (e.g. و -> "v", ق -> "q").
_TRANSLITERATION: dict[str, str] = {
    "ا": "a", "آ": "a", "ب": "b", "پ": "p", "ت": "t", "ث": "s",
    "ج": "j", "چ": "ch", "ح": "h", "خ": "kh", "د": "d", "ذ": "z",
    "ر": "r", "ز": "z", "ژ": "zh", "س": "s", "ش": "sh", "ص": "s",
    "ض": "z", "ط": "t", "ظ": "z", "ع": "", "غ": "gh", "ف": "f",
    "ق": "q", "ک": "k", "گ": "g", "ل": "l", "م": "m", "ن": "n",
    "و": "v", "ه": "h", "ی": "y", "ء": "", "ؤ": "v", "ئ": "y",
    "ة": "h", "ۀ": "e", "ٔ": "",
}

_ASCII_KEEP_RE = re.compile(r"[^a-z0-9]+")
# Persian letters, ZWNJ is treated as a word boundary, Persian/ASCII digits.
_FA_KEEP_RE = re.compile(r"[^\u0621-\u06cc0-9\u06f0-\u06f9]+")


def slugify_fa(
    text: str,
    *,
    separator: str = "-",
    transliterate: bool = True,
    max_length: int | None = None,
) -> str:
    """Return a URL-safe slug for Persian *text*.

    Args:
        text: Input text (normalized first, so Arabic ي/ك etc. are fine).
        separator: String placed between words.
        transliterate: If true (default), produce an ASCII slug using
            letter-by-letter transliteration. If false, keep Persian
            letters and Persian digits.
        max_length: If given, truncate the slug to at most this many
            characters, without leaving a trailing separator.

    Examples:
        >>> slugify_fa("سلام دنیا!")
        'slam-dnya'
        >>> slugify_fa("سلام دنیا!", transliterate=False)
        'سلام-دنیا'
        >>> slugify_fa("کتاب ۱۲۳")
        'ktab-123'
    """
    if not isinstance(text, str):
        raise TypeError(f"expected str, got {type(text).__name__}")
    if max_length is not None and max_length < 0:
        raise ValueError("max_length must be non-negative")

    normalized = normalize_text(text)

    if transliterate:
        latin = "".join(
            _TRANSLITERATION.get(ch, ch) for ch in to_english_digits(normalized)
        ).lower()
        slug = _ASCII_KEEP_RE.sub(separator, latin)
    else:
        slug = _FA_KEEP_RE.sub(separator, to_persian_digits(normalized))

    slug = slug.strip(separator) if separator else slug
    # Collapse any repeated separators created by the substitutions above.
    if separator:
        slug = re.sub(re.escape(separator) + r"{2,}", separator, slug)

    if max_length is not None:
        slug = slug[:max_length].rstrip(separator) if separator else slug[:max_length]
    return slug
