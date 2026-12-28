# Citation

Single values from five open sources and one database, each with its source in the column `source` of `extract/bands.csv`. The keys are those of `refs/`:

- `nistcovib2026`: NIST Chemistry WebBook, carbon monoxide. The free molecule, 2143 cm⁻¹.
- `eliasmetalcarbonyls`: A. J. Elias, slides on the infrared spectra of metal carbonyls, Indian Institute of Technology Delhi, <https://web.iitd.ac.in/~sdeep/Elias_Inorg_lec_6.pdf>. The bands without another key, all bands of `places.csv` and all bands of `three-co.csv`.
- `berg2025`: Journal of the American Chemical Society 147, 2025, 3039 to 3046, <https://doi.org/10.1021/jacs.4c09595>. [Fe(CO)₆]²⁺.
- `bohnenberger2019`: Nature Communications 10, 2019, 624, <https://doi.org/10.1038/s41467-019-08517-2>. [Cr(CO)₆]⁺.
- `schmitt2021`: Angewandte Chemie International Edition 60, 2021, 14800 to 14805, <https://doi.org/10.1002/anie.202102216>. Ni(CO)₄ as a gas.

The stiffness, the shares and the line are our own work. `fetch.py` makes them, and anybody can run it again.

## Files

| File | What it holds |
| --- | --- |
| `extract/bands.csv` | free CO and ten complexes with nothing but CO: the band in the infrared, the stiffness of the spring, the share of free CO, the band with carbon-13 in each CO, and for six CO the place of the line and the distance from it |
| `extract/places.csv` | CO on one, two and three metals: one example each, and the range that the slides give |
| `extract/three-co.csv` | seven complexes of molybdenum with three CO at right angles: both bands, the mean, the gap and the stiffness |

## Uncertainty

- The bands come from different laboratories, some from a gas, some from a solution and some from a solid. The surroundings move a band by some units, for a charged complex by more than for a neutral one. No source gives an uncertainty for each value. Do not read a difference below about 10 cm⁻¹ between two rows as a fact about the two metals.
- The slides do not name the papers behind their numbers. For Ni(CO)₄ and for Cr(CO)₆ open papers give the same value or one that differs by less than 20 cm⁻¹.
- The stiffness treats one C and one O atom as a pair that swings by itself. In a complex the CO pull at each other, so the number is a guide to compare and not a measured constant.
- The line is a straight line through the five octahedra with 18 electrons. The five points lie up to 18 cm⁻¹ from it. It is a habit of five complexes and no law of nature.
- Free CO is given as 2143, rounded from 2143.2 to 2143.3.
- A band with carbon-13 is worked out for a complex in which each CO has it. With one heavy carbon among light ones the step is smaller, because the CO swing together.
