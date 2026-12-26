# Citation

J. W. Zheng and O. Lafontant-Joseph, *IUPAC Digitized pKa Dataset*, version 2.4a, International Union of Pure and Applied Chemistry, 2026. doi:[10.5281/zenodo.7236452](https://doi.org/10.5281/zenodo.7236452). Read as the file `iupac_high-confidence_v2_4.csv` at <https://github.com/IUPAC/Dissociation-Constants>. The book reference is `iupac2026`.

The table has the constants of three printed collections: E. P. Serjeant and B. Dempsey, *Ionisation Constants of Organic Acids in Aqueous Solution*, 1979, and D. D. Perrin, *Dissociation Constants of Organic Bases in Aqueous Solution*, 1965, with its supplement of 1972.

## What the numbers are

Constants in water. For a base the number belongs to the partner, the ion that has the proton. The first table has ten guests, each of them on benzoic acid and on aniline. The second has the partners of the bases in Chapter 12 of O2. Each row has the number of its record, so that a reader finds the method and the remarks in the source.

## Files

| File | What it holds |
| --- | --- |
| `extract/guests.csv` | The guest, its place (across from the group, or two steps away), the molecule that carries it, the value, the record, the constant of the record, the assessment of the source and the mark of the paper in the source |
| `extract/partners.csv` | The base, the temperature, and the same columns |

## Uncertainty

- The source calls a value *reliable* when its error is about 0.005 or less, *approximate* up to about 0.04, and *uncertain* above this.
- For many substances the source has several values. We took one with the best word, at low concentration of salt.
- The values of the paper `B91` were computed by the source from the thermodynamic data in that paper.
- The value of tributylamine was extrapolated from mixtures of water and ethanol. The values of ethanamide and benzamide are from strong acid or from rates, not from a pH meter.
- The value of 4-aminobenzoic acid is its `pKa1` in the source. In water a part of this molecule has moved its own proton to the nitrogen atom, so the number is not for the COOH group only.
- The source has more than one value for ethanamide at 25 °C: −0.63 and 0.37. We took the one with the better word.
- The value of trimethoprim was measured at 20 °C, all others at 25 °C.
- Ammonia is not in the source, since the collections are of organic bases.
