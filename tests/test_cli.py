from fa_text_tools.cli import main


def test_cli_normalize(capsys):
    assert main(["normalize", "يك كتاب"]) == 0
    assert capsys.readouterr().out.strip() == "یک کتاب"


def test_cli_slug(capsys):
    assert main(["slug", "سلام دنیا"]) == 0
    assert capsys.readouterr().out.strip() == "slam-dnya"
    assert main(["slug", "--keep-persian", "سلام دنیا"]) == 0
    assert capsys.readouterr().out.strip() == "سلام-دنیا"


def test_cli_words(capsys):
    assert main(["words", "123"]) == 0
    assert capsys.readouterr().out.strip() == "صد و بیست و سه"


def test_cli_phone(capsys):
    assert main(["phone", "09123456789"]) == 0
    assert capsys.readouterr().out.strip() == "+989123456789"


def test_cli_phone_invalid_returns_error(capsys):
    assert main(["phone", "123"]) == 2
    assert "error" in capsys.readouterr().err


def test_cli_jalali(capsys):
    assert main(["jalali", "2024-03-20"]) == 0
    assert capsys.readouterr().out.strip() == "1 فروردین 1403"
    assert main(["jalali", "--persian-digits", "2024-03-20"]) == 0
    assert capsys.readouterr().out.strip() == "۱ فروردین ۱۴۰۳"
