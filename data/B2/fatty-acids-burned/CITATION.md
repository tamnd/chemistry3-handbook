# Citation

P. J. Linstrom and W. G. Mallard (editors), *NIST Chemistry WebBook, NIST Standard Reference Database Number 69*, National Institute of Standards and Technology, <https://webbook.nist.gov/>, the pages with the numbers of the column `nist_id`. Read on 2026-12-26.

All seven numbers come from one work, as the pages name it: N. Adriaanse, H. Dekker and J. Coops, *Heats of combustion of normal saturated fatty acids and their methyl esters*, Rec. Trav. Chim. Pays-Bas 84 (1965) 393 to 407. We did not open this work. The reference of the book is `nistfattyacids2026` in `refs/`.

## What the numbers are

The heat that comes out when one mole of the *liquid* acid burns in oxygen, with carbon dioxide as a gas and water as a liquid. The sign is left out: all seven reactions give heat. The longer acids are solid at 25 °C, so their numbers for the liquid are corrected ones. The molar masses are ours, from the atomic masses of `elements.yaml`.

## Uncertainty

It is the one of the pages, 0.8 to 1.9 kJ/mol. But groups differ by more than their own uncertainty. For liquid hexadecanoic acid the page also has 10028.6 kJ/mol (Lebedeva 1964), which is 51 kJ/mol more, and for the solid 9977.6 kJ/mol (Swain and others 1964). So all rows were taken from one group. No person has compared our rows with the pages.

## Files

| File | What it holds |
| --- | --- |
| `extract/fatty-acids.csv` | Seven acids with 8 to 20 carbon atoms: formula, state, molar mass, heat of burning, uncertainty and source |
| `typed-again/fatty-acids.csv` | The same rows a second time, by the same AI agent. No person has compared them with the pages |
