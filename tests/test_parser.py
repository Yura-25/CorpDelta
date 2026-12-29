import json
from decimal import Decimal
from pathlib import Path

from corpdelta.parser import parse_company

FIXTURES = Path(__file__).parent / "fixtures"


def test_parses_company_Orlen():
    text = (FIXTURES / "0000028860.json").read_text(encoding="utf-8")
    company = parse_company(json.loads(text))

    assert company.krs_num == "0000028860"
    assert company.last_entry_num == 223
    assert company.legal_form == "SPÓŁKA AKCYJNA"
    assert company.capital == Decimal("1451177561.25")
    assert company.currency == "PLN"


def test_parses_company_liquidation():
    text = (FIXTURES / "0000889234.json").read_text(encoding="utf-8")
    company = parse_company(json.loads(text))

    assert company.krs_num == "0000889234"
    assert company.last_entry_num == 16
    assert company.legal_form == "SPÓŁKA Z OGRANICZONĄ ODPOWIEDZIALNOŚCIĄ"
    assert company.capital == Decimal("5000.00")
    assert company.currency == "PLN"


def test_orlen_no_capital():
    text = (FIXTURES / "0000028860_no_capital.json").read_text(encoding="utf-8")
    company = parse_company(json.loads(text))

    assert company.krs_num == "0000028860"
    assert company.last_entry_num == 223
    assert company.legal_form == "SPÓŁKA AKCYJNA"
    assert company.capital is None
    assert company.currency is None
