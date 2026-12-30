import pytest

from fa_text_tools import number_to_words_fa


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (0, "صفر"),
        (1, "یک"),
        (9, "نه"),
        (10, "ده"),
        (11, "یازده"),
        (19, "نوزده"),
        (20, "بیست"),
        (21, "بیست و یک"),
        (42, "چهل و دو"),
        (99, "نود و نه"),
        (100, "صد"),
        (101, "صد و یک"),
        (123, "صد و بیست و سه"),
        (200, "دویست"),
        (999, "نهصد و نود و نه"),
        (1000, "یک هزار"),
        (1403, "یک هزار و چهارصد و سه"),
        (2000, "دو هزار"),
        (10000, "ده هزار"),
        (123456, "صد و بیست و سه هزار و چهارصد و پنجاه و شش"),
        (1000000, "یک میلیون"),
        (2500000, "دو میلیون و پانصد هزار"),
        (1000000000, "یک میلیارد"),
        (
            123456789012,
            "صد و بیست و سه میلیارد و چهارصد و پنجاه و شش میلیون "
            "و هفتصد و هشتاد و نه هزار و دوازده",
        ),
        (999999999999, None),  # checked separately below
        (-1, "منفی یک"),
        (-42, "منفی چهل و دو"),
    ],
)
def test_number_to_words(value, expected):
    if expected is None:
        result = number_to_words_fa(value)
        assert result.startswith("نهصد و نود و نه میلیارد")
        assert result.endswith("نهصد و نود و نه")
    else:
        assert number_to_words_fa(value) == expected


def test_too_large_raises():
    with pytest.raises(ValueError):
        number_to_words_fa(1_000_000_000_000)
    with pytest.raises(ValueError):
        number_to_words_fa(-1_000_000_000_000)


@pytest.mark.parametrize("bad", [1.5, "123", None, True, False])
def test_non_int_raises(bad):
    with pytest.raises(TypeError):
        number_to_words_fa(bad)
