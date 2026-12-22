# Citation

*Selected Values of Chemical Thermodynamic Properties*, National Bureau of Standards Technical Note 270, Washington, D.C.:

- Part 3, D. D. Wagman, W. H. Evans, V. B. Parker, I. Halow, S. M. Bailey and R. H. Schumm, January 1968. doi:[10.6028/NBS.TN.270-3](https://doi.org/10.6028/NBS.TN.270-3)
- Part 4, the same authors, May 1969. doi:[10.6028/NBS.TN.270-4](https://doi.org/10.6028/NBS.TN.270-4)
- Part 6, V. B. Parker, D. D. Wagman and W. H. Evans, November 1971. doi:[10.6028/NBS.TN.270-6](https://doi.org/10.6028/NBS.TN.270-6)
- Part 8, D. D. Wagman, W. H. Evans, V. B. Parker, R. H. Schumm and R. L. Nuttall, May 1981. doi:[10.6028/NBS.TN.270-8](https://doi.org/10.6028/NBS.TN.270-8)

The book reference is `wagman1968` in `refs/wagman1968.yaml`.

## What it is

The authors read the measurements of many papers and chose one set of values that fits together. For each species the tables have the enthalpy of formation, the Gibbs energy of formation, the entropy and the heat capacity at 298.15 K. This folder has 150 species that volume P2 needs, and `fetch.py` makes the table `thermo/nbs270.yaml` from them. `chb` compares the examples of the volume with that table.

## Files

| File | What it holds |
| --- | --- |
| `extract/values.csv` | The part, the printed page and the four values of 150 species, as they are printed: kcal/mol for the enthalpy and the Gibbs energy, cal/(K mol) for the entropy and the heat capacity, a gas at 1 atm. `nan` is an empty place |
| `extract/revised.csv` | Three values that the source itself changed later, from the list at the end of part 8 |

A species has the name that `chb` uses. The source writes c for a crystal, liq for a liquid and "std. state, m = 1" for a solute, and here they are cr, l and aq.

## The conversion

1 cal is 4.184 J. A gas goes from 1 atm to 1 bar: its entropy grows by 0.109 J/(K mol), and a Gibbs energy of formation changes by 0.033 kJ/mol for each mole of gas that the formation makes or uses. The enthalpies do not change. The head of `fetch.py` has the formulas.

## Two typings

Both files were typed two times from the page images. The second typist did not see the first typing and did not use the text layer of the scan. `typed-again/` has the second typing, and the two have the same numbers in every place. A program gave both the same form, `nan` for an empty place and no plus sign. Both typists were programs that read images. No person has compared the tables with the pages yet. The two rows of tin, Sn(cr) and Sn^2+(aq), came later, and they are an exception: one reader took them from the page image of page 181 of part 3 and wrote the same rows in both files. The source gives the ion in water with HCl, not at m = 1.

## Uncertainty

- The source gives no uncertainty for a single value. It says that in general the uncertainty is between 2 and 20 units of the last figure. So the enthalpy of water, -68.315 kcal/mol, is known to between 0.002 and 0.02 kcal/mol.
- For each of the first 148 species the converted Gibbs energy was compared with the enthalpy minus T times the entropy. For 145 the two agree within 0.2 kJ/mol and the rounding of the source.
- The other three are Na2CO3, its hydrate with 10 H2O, and NaHCO3. The source prints a note that it relaxed the relation there. `thermo/nbs270.yaml` leaves out the Gibbs energy of these three.
- Eight species were compared with the CODATA key values of 1989. The enthalpies differ by less than 0.5 kJ/mol and the entropies by less than 0.8 J/(K mol).
- The values are older than the ones of CODATA, and newer measurements are not in them.

## Misprints and revised values

`extract/values.csv` keeps the number of the first page, and the table takes the revised one.

- Page 86 of part 3 has -260.17 kcal/mol for the Gibbs energy of formation of the ion H2PO4-. Parts 4, 7 and 8 correct it to -270.17. Only the corrected value fits the enthalpy and the entropy: the error is 42 kJ/mol.
- Part 8 has new values for the Gibbs energy and the entropy of the gas N, 108.886 and 36.613 in place of 108.883 and 36.622.
- The lists of corrections in parts 4, 5, 7 and 8 were searched in the text layer of the scan for the first 148 species (not for the two of tin), and the pages with a hit were read on the image. No other species of this folder is in them.
