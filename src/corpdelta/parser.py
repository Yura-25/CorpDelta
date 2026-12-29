from decimal import Decimal

from corpdelta.models import Company


def parse_company(record: dict) -> Company:
    odpis = record["odpis"]
    naglowekA = odpis["naglowekA"]

    krs_num = naglowekA["numerKRS"]
    last_entry_num = naglowekA["numerOstatniegoWpisu"]

    dane = odpis["dane"]
    dzial1 = dane["dzial1"]
    danePodmiotu = dzial1["danePodmiotu"]

    legal_form = danePodmiotu["formaPrawna"]

    if "kapital" in dzial1:
        kapital = dzial1["kapital"]
        wysokoscKapitaluZakladowego = kapital["wysokoscKapitaluZakladowego"]
        wartosc = wysokoscKapitaluZakladowego["wartosc"].replace(",", ".")
        capital = Decimal(wartosc)

        currency = wysokoscKapitaluZakladowego["waluta"]
    else:
        capital = None
        currency = None

    return Company(
        krs_num=krs_num,
        last_entry_num=last_entry_num,
        legal_form=legal_form,
        capital=capital,
        currency=currency,
    )
