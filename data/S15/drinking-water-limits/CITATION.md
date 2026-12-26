# Citation

U.S. Environmental Protection Agency, "National Primary Drinking Water Regulations", <https://www.epa.gov/ground-water-and-drinking-water/national-primary-drinking-water-regulations>, read on 2026-12-24. The book reference is `epadrinking2026`.

## File

`extract/limits.csv` has eight rows of the long table of this page.

| Column | What it holds |
| --- | --- |
| `substance` | the name, short |
| `kind` | `limit` for a maximum contaminant level, `action level` for copper and lead |
| `mg_per_litre` | the number in mg/L, written with the digits of the page |
| `counted_as` | the atom that the mass belongs to |

`fetch.py` reads the page and compares its eight numbers with this file. It says so when the agency has changed one of them.

`SHA256SUMS` has the checksum of the page as it was on 2026-12-24. The page itself is not in this folder. The agency changes the page from time to time, so a newer copy has another checksum, and only the eight numbers count.

## Uncertainty

The numbers are legal limits and not measurements, so they have no error of a measurement. The page writes them with one to three digits, and we keep these digits. No person has compared this file with the page yet; a program has.

## What to know

- The page gives nitrate "measured as Nitrogen". So 10 mg/L is the mass of the nitrogen in the nitrate, and not of the whole ion.
- Copper and lead have no limit but an action level. Above it a water supplier must do something.
- These are the numbers of one country. They change with new laws.
