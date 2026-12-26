# Citation

S. Zhen and B. Bugbee, "Substituting Far-Red for Traditionally Defined Photosynthetic Photons Results in Equal Canopy Quantum Yield for CO2 Fixation and Increased Photon Capture During Long-Term Studies: Implications for Re-Defining PAR", *Frontiers in Plant Science* 2020, 11, 581156. <https://doi.org/10.3389/fpls.2020.581156>, read at the publisher on 2026-12-25. The reference of the book is `zhen2020`.

## Files

| File | Source | What it holds |
| --- | --- | --- |
| `extract/lamps.csv` | Table 1 | for four lamps: dry mass of the shoots and of the roots in g, leaf area in cm², leaf mass for each area in g/m², share of the photons that one leaf takes up |

Masses and areas belong to the four plants of one chamber. The numbers in the names of the lamps are µmol of photons on a square metre in a second. The other rows of the table (fresh mass, chlorophyll and more) and its letters for the tests of difference are left out.

Two numbers of the text are used too, and they stand in `fetch.py`: 0.057 mol of CO₂ for each mole of photons that the plants took up, with an uncertainty of 0.002, and 0.61 of the caught carbon that stays in the plant, with 0.02.

## Measured or computed

The table is measured. The moles of carbon, of caught CO₂ and of photons in the book are ours and not in the paper. `fetch.py --check` computes them. They take 30 g of dry mass for one mole of carbon.

## Two typings

`extract/` was taken by a program out of the text of the page. `typed-again/` was typed by an AI agent. No person has compared the tables with the page yet.

## Uncertainty

The table has none, only letters that say which lamps differ. The share of one leaf is not the share of the whole crop.

## The checksum of the page

`zhen2020-page.txt` in `SHA256SUMS` is the text of the page without its tags, as it was read on 2026-12-25. A later copy can have other bytes. Compare the table, and not the checksum.
