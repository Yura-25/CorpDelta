# CorpDelta
On a typical weekday, more than 3000 Polish companies change their official records. CorpDelta tells you when one of them is your supplier.


Companies rarely find out in time that a supplier has gone into liquidation, owes taxes or has merged with another firm. That information is public in KRS (the national company register), and checking it manually daily is inconvenient, and time consuming if many companies need to be checked.

**Status**: Initial scope written, uv set up.

## How it works
1) Daily change list 
2) Keep watched companies 
3) Fetch the record
4) Compare with the saved version
5) Save the changes
6) Telegram alert

## What it tracks
1. Trouble signals: liquidation, suspension, tax arrears, bankruptcy-related entries
2. Legal form
3. Capital
4. Who can sign for the company, and how
5. Takeovers and mergers

## Not in version one
branches, parent companies, other registers, user accounts, a web frontend.

## Data source

Company data comes from the [KRS API](https://prs.ms.gov.pl/krs/openApi), run by the
Polish Ministry of Justice and [listed on dane.gov.pl](https://dane.gov.pl/pl/dataset/27606)
under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).

CorpDelta is an independent project, not affiliated with the Ministry.

## License

The code is released under the [MIT License](LICENSE).