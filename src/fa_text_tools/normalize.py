"""Persian/Arabic character normalization.

The goal is practical cleanup of text typed with Arabic keyboards or copied
from mixed sources, so that search, comparison, and storage behave
consistently. This is deliberately conservative: it does not try to correct
spelling or grammar.
"""

from __future__ import annotations

import re
import unicodedata

# Arabic-script characters commonly typed instead of their Persian forms.
_CHAR_MAP: dict[str, str] = {
    "\u064a": "\u06cc",  # ي (Arabic yeh)      -> ی (Persian yeh)
    "\u0649": "\u06cc",  # ى (alef maksura)    -> ی
    "\u0626": "\u06cc",  # ئ (yeh with hamza)  -> ی
    "\u0643": "\u06a9",  # ك (Arabic kaf)      -> ک (Persian kaf / keheh)
    "\u0629": "\u0647",  # ة (teh marbuta)     -> ه
    "\u0623": "\u0627",  # أ (alef, hamza above) -> ا
    "\u0625": "\u0627",  # إ (alef, hamza below) -> ا
    "\u0624": "\u0648",  # ؤ (waw with hamza)  -> و
    "\u06be": "\u0647",  # ھ (heh doachashmee) -> ه
    "\u06c1": "\u0647",  # ہ (heh goal)        -> ه
    "\u06d2": "\u06cc",  # ے (bari ye)         -> ی
    "\u0671": "\u0627",  # ٱ (alef wasla)      -> ا
}

_TRANSLATION = str.maketrans(_CHAR_MAP)

# Arabic vowel marks / diacritics (fatha, damma, kasra, shadda, sukun,
# tanwin, superscript alef, and related marks).
_DIACRITICS_RE = re.compile(
    "[\u064b-\u0652\u0654\u0655\u0670\u06d6-\u06dc\u06df-\u06e4\u06e7\u06e8\u06ea-\u06ed]"
)
_TATWEEL = "\u0640"  # ـ kashida, used for justification/stretching
_ZWNJ = "\u200c"
_MULTISPACE_RE = re.compile(r"[ \t\u00a0]+")
# Spaces adjacent to a ZWNJ defeat its purpose; drop them.
_SPACE_AROUND_ZWNJ_RE = re.compile(r"[ ]*(\u200c)[ ]*")


def normalize_text(
    text: str,
    *,
    remove_diacritics: bool = True,
    remove_tatweel: bool = True,
    normalize_spaces: bool = True,
) -> str:
    """Normalize Persian/Arabic text to canonical Persian characters.

    Args:
        text: Input text.
        remove_diacritics: Strip Arabic vowel marks (harakat). On by
            default because everyday Persian text rarely carries them and
            they break matching; turn it off for vocalized/religious text.
        remove_tatweel: Strip tatweel/kashida (ـ) stretching characters.
        normalize_spaces: Collapse runs of spaces/tabs/non-breaking spaces
            to a single space and remove spaces around zero-width
            non-joiners (ZWNJ).

    Returns:
        The normalized text. Leading/trailing whitespace is preserved
        except that runs of spaces are collapsed.

    Example:
        >>> normalize_text("يك كتابِ خوبـــ")
        'یک کتاب خوب'
    """
    if not isinstance(text, str):
        raise TypeError(f"expected str, got {type(text).__name__}")

    result = unicodedata.normalize("NFC", text).translate(_TRANSLATION)

    if remove_diacritics:
        result = _DIACRITICS_RE.sub("", result)
    if remove_tatweel:
        result = result.replace(_TATWEEL, "")
    if normalize_spaces:
        result = _SPACE_AROUND_ZWNJ_RE.sub(_ZWNJ, result)
        result = _MULTISPACE_RE.sub(" ", result)
    return result
