# Citation

J.-M. Frère, O. Verlaine and A. Matagne, "The measurement of true initial rates is not always absolutely necessary to estimate enzyme kinetic parameters", *Scientific Reports* **13**, 15053 (2023). doi:[10.1038/s41598-023-41805-y](https://doi.org/10.1038/s41598-023-41805-y). The data are at Zenodo, version 4, doi:[10.5281/zenodo.10059024](https://doi.org/10.5281/zenodo.10059024).

The book reference is `frere2023` in `refs/frere2023.yaml`.

## What was measured

An enzyme opens a ring in the dye nitrocefin, and the solution turns from yellow to red. A spectrophotometer reads the absorbance each half second for about a minute. The paper says at which wavelength, at which temperature and with how much enzyme. The files do not say it. `data/P4/frere-enzyme/CITATION.md` has these conditions.

This is a data set to analyse, and not a recipe.

## Files

Three of the 18 files of the runs, as they lie in the archive, byte for byte. The lines end with two characters, CR and LF, as the authors saved them.

| File | Lines | Readings | Times with two points |
| --- | --: | --: | --: |
| `raw/vo201.csv` | 145 | 133 | 13 |
| `raw/vo401.csv` | 172 | 160 | 40 |
| `raw/vo604.csv` | 155 | 143 | 23 |

**Nobody edits a file in `raw/`.** They are here because of their faults: the volume F5 shows in Chapter 3 how one reads a file like this and mends it with a program. The mended table is made by `examples/F5/cmd/03-mend`, and it is not kept here.

## What stands in the files that is not clean

- The head has no sign of its own, and the names of the columns stand in line 10.
- From 1 minute on, each time has two points: `1.091.667` for 1.091667. We think that a program for tables has put a point after each three digits. This is our guess, and the authors do not say it.
- Under the readings stands a line with one or three signs and no number, and then `final;0,217` with a decimal comma, the reading after all the dye has reacted.
- The head says `Ordinate ;min` and `Abscissa ;A`. The column `min` stands first and has the times.
- Two of the files have two empty fields more in each line than in their head.

The extract in `data/P4/frere-enzyme` has the same runs, mended, with each sixth reading.

## Uncertainty

- The absorbance is written with four digits after the point. The files give no uncertainty.
- Five runs with the same amount of dye differ by about 5 percent in their first slope (`data/P4/frere-enzyme`).
- The first reading is not the moment of the mixing. A few seconds are lost.
