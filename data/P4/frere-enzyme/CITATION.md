# Citation

J.-M. Frère, O. Verlaine and A. Matagne, "The measurement of true initial rates is not always absolutely necessary to estimate enzyme kinetic parameters", *Scientific Reports* **13**, 15053 (2023). doi:[10.1038/s41598-023-41805-y](https://doi.org/10.1038/s41598-023-41805-y). The data are at Zenodo, version 4, doi:[10.5281/zenodo.10059024](https://doi.org/10.5281/zenodo.10059024).

The book reference is `frere2023` in `refs/frere2023.yaml`.

## What was measured

An enzyme of a bacterium, the β-lactamase P99, opens a ring in the dye nitrocefin, and the solution turns from yellow to red. The spectrophotometer reads the absorbance at 462 nm each half second for about a minute, at 30 °C and pH 8.2, with 0.6 nmol/L of enzyme. One micromole of reacted dye in a litre changes the absorbance by 0.015. There are 18 runs with five amounts of dye.

This is a data set to analyse, and not a recipe.

## Files

| File | What it holds |
| --- | --- |
| `extract/runs.csv` | For each run the amount of dye that the authors name, in µmol/L, and the absorbance after all of it has reacted |
| `extract/readings.csv` | Each sixth reading of each run, so one each 3 s: run, time in s, absorbance |

`fetch.py` reads both from the 18 files of the authors, so nobody typed them. Three more files in the archive are copies of runs 203, 403 and 404 with small changes, and we leave them out.

The dye at the start of a run is (absorbance at the end − first reading)/0.015. It lies within 12 percent of the amount that the authors name. The book uses the amount from the end.

## Uncertainty

- Five runs with the same amount of dye differ by about 5 percent in their first slope.
- The times in the files are in minutes, and some of them have two points in them (1.091.667 for 1.091667). `fetch.py` mends this.
- The first reading is not the moment of the mixing. A few seconds are lost, and some dye had reacted by then.

## What the paper found

With the integrated law K_M = 31 ± 3 µmol/L and k_cat = 920 ± 40 per second. An earlier value from initial rates is 25 ± 1 µmol/L. Our own fits to these runs are in Chapter 11 of P4. They are computed, and nobody has compared them with a second program.
