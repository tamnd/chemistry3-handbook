# Citation

J. Zhu, Y. Wang, Y. Huang, R. B. Gopaluni, Y. Cao, M. Heere, M. J. Mühlbauer, L. Mereacre, H. Dai, X. Liu, A. Senyshyn, X. Wei, M. Knapp and H. Ehrenberg, "Data-driven capacity estimation of commercial lithium-ion batteries from voltage relaxation (datasets)", Zenodo (2022), doi:10.5281/zenodo.6405084, <https://zenodo.org/records/6405084>.

The book reference is `zhu2022` in `refs/zhu2022.yaml`. The file that was read is `Dataset_2_NCM_battery.zip` (737 MB, 55 tables, one for each cell). It is too large for this repository. `fetch.py` downloads it, and `SHA256SUMS` has its checksum.

## What the numbers are

Lithium-ion cells of one type, with nickel, cobalt and manganese in the oxide, were charged and discharged again and again. 23 cells were kept at 25 °C, 4 at 35 °C and 28 at 45 °C. The tables of the source have a row for every few seconds, with the time, the voltage, the current and the charge that has gone out. We took the largest discharge of each cycle, and call it the capacity of this cycle.

This is a data set to analyse. Do not do the experiment: a lithium-ion cell that is opened, bent, heated or charged in a wrong way can burn.

## Files

| File | What it holds |
| --- | --- |
| `extract/capacity.csv` | The capacity in mAh of each cell, for the first cycle, each tenth one and the last one. The name of a cell has its temperature and its number: `25-5` is the source file `CY25-05_1-#5` |
| `extract/cells.csv` | One row for each cell: the temperature, the last cycle, the length of the test in days, and the capacity at the cycles 1, 100, 200, 300, 400, 500 and the last one. A field is empty when the cell has no such cycle |
| `extract/voltage.csv` | One discharge, the third one of cell 25-5: the charge that has gone out in mAh, and the voltage. About each seventieth part of the source rows |

## Two ways

The capacities were taken out by two programs, `fetch.py` and an older one that reads the tables with another reader. At the end of the first day the older one had read 44 of the 55 cells. All 2304 numbers of these cells were the same to 0.1 mAh.

## Uncertainty

- The source gives no error for the capacity. Cells of the same type differ in their first cycle: from 3147 to 3243 mAh at 25 °C, and from 3286 to 3349 mAh at 45 °C.
- 18 cells ran until about 2500 mAh were left: 4 at 25 °C, 4 at 35 °C and 10 at 45 °C. The files of the other 37 end earlier. Two of these had 2525 and 2526 mAh at the end.

## Misfits

The extract has the numbers as the source gives them.

- Some cycles were not complete. In many cells the cycles 51, 102, 153 and so on are short ones, with a quarter to a half of the capacity. Two of them, 510 and 1020, are in our steps of ten, and only the cells at 35 °C ran so long with this pattern.
- Cycle 200 of the cells 45-16, 45-19, 45-22, 45-24 and 45-26 was broken off.
- Leave these cycles out when you draw a curve.
