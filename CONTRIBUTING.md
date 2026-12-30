# Contributing to fa-text-tools

Thanks for your interest in improving fa-text-tools! Contributions of all
sizes are welcome: bug reports, documentation fixes, new utilities, and
especially corrections from native Persian speakers.

## Getting started

```bash
git clone <repository-url>
cd fa-text-tools
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
python -m pytest
```

The library itself has **no runtime dependencies** and supports
Python ≥ 3.9. Please keep it that way: new features should use only the
standard library.

## Making a change

1. Open an issue first for anything larger than a small fix, so we can
   agree on the API before you write code.
2. Create a branch from `main`.
3. Add or update tests for your change — every public function is covered
   by the pytest suite in `tests/`, and docstring examples must stay
   accurate.
4. Run the full test suite: `python -m pytest`.
5. Update `CHANGELOG.md` under the "Unreleased" heading.
6. Open a pull request describing what changed and why. Examples with
   real Persian text are especially helpful for reviewers.

## Style notes

- Follow the existing code style: type hints on public functions,
  docstrings with examples, small focused modules under
  `src/fa_text_tools/`.
- Persian strings in code and tests should use Persian characters
  (ی/ک, not ي/ك) unless the test is specifically about Arabic input.
- Prefer conservative, well-documented behavior over clever heuristics.
  If a conversion is inherently ambiguous (like slug transliteration),
  say so in the docstring.

## Reporting bugs

Please include:

- the input text (copy-pasteable, not a screenshot),
- what you expected,
- what actually happened,
- your Python version and fa-text-tools version.

## Code of conduct

This project follows the [Code of Conduct](CODE_OF_CONDUCT.md). By
participating, you agree to uphold it.
