"""Command-line interface: ``fa-text-tools <command> <text>``."""

from __future__ import annotations

import argparse
import datetime
import sys
from collections.abc import Sequence

from . import __version__
from .jalali import format_jalali_date
from .normalize import normalize_text
from .numbers import number_to_words_fa
from .phone import normalize_iranian_mobile
from .slugify import slugify_fa


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="fa-text-tools",
        description="Persian text utilities (normalize, slug, number words, phone, Jalali date).",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("normalize", help="normalize Persian/Arabic characters")
    p.add_argument("text")

    p = sub.add_parser("slug", help="make a URL slug from Persian text")
    p.add_argument("text")
    p.add_argument(
        "--keep-persian",
        action="store_true",
        help="keep Persian letters instead of transliterating to ASCII",
    )

    p = sub.add_parser("words", help="write an integer in Persian words")
    p.add_argument("number", type=int)

    p = sub.add_parser("phone", help="normalize an Iranian mobile number to +98 form")
    p.add_argument("number")

    p = sub.add_parser("jalali", help="format a Gregorian date (YYYY-MM-DD) as Jalali")
    p.add_argument("date", help="date in YYYY-MM-DD format")
    p.add_argument("--persian-digits", action="store_true")
    p.add_argument("--weekday", action="store_true", help="include the weekday name")

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.command == "normalize":
            print(normalize_text(args.text))
        elif args.command == "slug":
            print(slugify_fa(args.text, transliterate=not args.keep_persian))
        elif args.command == "words":
            print(number_to_words_fa(args.number))
        elif args.command == "phone":
            print(normalize_iranian_mobile(args.number))
        elif args.command == "jalali":
            value = datetime.date.fromisoformat(args.date)
            print(
                format_jalali_date(
                    value,
                    persian_digits=args.persian_digits,
                    with_weekday=args.weekday,
                )
            )
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
