# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.1.0] - 2026-12-30

### Added

- `normalize_text` for Persian/Arabic character normalization, with
  optional diacritic/tatweel removal and space/ZWNJ cleanup.
- Digit conversion between English, Persian, and Arabic-Indic digits
  (`to_english_digits`, `to_persian_digits`, `to_arabic_digits`).
- `slugify_fa` for ASCII (transliteration-lite) and Persian Unicode slugs.
- `number_to_words_fa` for integers up to hundreds of billions.
- Iranian mobile number validation and `+98` normalization
  (`is_valid_iranian_mobile`, `normalize_iranian_mobile`).
- Jalali calendar conversion and formatting (`gregorian_to_jalali`,
  `jalali_to_gregorian`, `format_jalali_date`, leap-year helpers).
- `fa-text-tools` command-line interface.
- pytest test suite and GitHub Actions CI.
