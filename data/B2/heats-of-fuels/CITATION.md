# Citation

P. J. Linstrom and W. G. Mallard (editors), *NIST Chemistry WebBook, NIST Standard Reference Database Number 69*, National Institute of Standards and Technology, <https://webbook.nist.gov/>, the pages with the numbers of the column `nist_id`. Read on 2026-12-25.

The references of the book are `nistglucose2026`, `nistpalmitic2026`, `nistethanol2026`, `nistalanine2026`, `nistglycine2026` and `nisturea2026` in `refs/`.

## What the numbers are

The heat that comes out when one mole burns in oxygen at 25 °C and 1 bar, with carbon dioxide as a gas, water as a liquid and nitrogen as a gas. The sign is left out: all six reactions give heat. The molar masses are ours, from the atomic masses of `elements.yaml`.

## Uncertainty

It is the one of the page. For glycine and urea the page has several values that do not agree well, and we took its mean. For alanine two values of 1904 and 1958 lie 13 kJ above and 44 kJ below the two later ones. We took the later ones. For urea the enthalpy of formation on the same page gives 632 kJ/mol. No person has compared our rows with the pages.

## Files

| File | What it holds |
| --- | --- |
| `extract/fuels.csv` | Six substances with their formula, state, molar mass, heat of burning, uncertainty and source |
| `typed-again/fuels.csv` | The same rows a second time, by the same AI agent. No person has compared them with the pages |
