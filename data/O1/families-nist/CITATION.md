# Citation

P. J. Linstrom and W. G. Mallard (editors), *NIST Chemistry WebBook*, NIST Standard Reference Database Number 69, National Institute of Standards and Technology, <https://webbook.nist.gov/chemistry/>, read on 2026-12-23.

The book reference is `linstrom2026` in `refs/linstrom2026.yaml`.

## What it holds

The normal boiling temperature of the straight alkanes with 1 to 12 carbons, the straight alcohols with 1 to 10 carbons and the OH at the end, the straight acids with 1 to 6 carbons, and four small molecules for comparison. Also the melting temperature of the straight alkanes with 5 to 12 carbons and of four acids with 18 carbons.

## Files

| File | What it holds |
| --- | --- |
| `extract/boiling.csv` | 32 rows: family, number of carbons, name, CAS number without its signs, temperature in kelvin, plus or minus, and where the number comes from |
| `extract/melting.csv` | 12 rows with the same columns |

`fetch.py` reads the numbers from the pages of the WebBook ("Phase change data"). Nothing was typed by hand. `SHA256SUMS` has the checksums of the 36 pages as they were on that day. NIST may change a page later.

## Uncertainty

- Where the WebBook gives a mean of many measurements, the file has the mean with the spread that NIST gives to it. The column `from` has the count.
- Where the WebBook has only single measurements, the file has one of them, with its authors. These are methoxyethane, methoxymethane, and three acids with a double bond.
- Nonan-1-ol has only 10 values, and its spread is 9 K. All other means have a spread of 4 K or less.
- The WebBook has three values for methoxyethane: 279.75 K, 283.2 K and 312.1 K. The third is 30 K above the others and does not fit. The file has the first.
- One author gives 289.45 K for the *cis* acid and 316.95 K for the *trans* acid with one double bond (Mod, Magne and others, 1960). The two come from one laboratory, so the file has them.
