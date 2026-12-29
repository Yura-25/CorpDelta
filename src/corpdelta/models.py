from decimal import Decimal

from pydantic import BaseModel


class Company(BaseModel):
    krs_num: str
    last_entry_num: int
    legal_form: str
    capital: Decimal | None = None
    currency: str | None = None
    signing_rules: str | None = None
    takeovers_mergers: list[str] = []
    trouble_signals: list[str] = []
