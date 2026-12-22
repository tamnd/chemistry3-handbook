# Citation

Roger G. Bates and Vincent E. Bower, "Standard potential of the silver-silver-chloride electrode from 0° to 95° C and the thermodynamic properties of dilute hydrochloric acid solutions", *Journal of Research of the National Bureau of Standards* **53**, 283-290 (1954). doi:[10.6028/jres.053.037](https://doi.org/10.6028/jres.053.037).

The book reference is `bates1954` in `refs/bates1954.yaml`.

## What was measured

The voltage of a cell without a salt bridge. A platinum electrode with hydrogen and a silver electrode with silver chloride stand in the same hydrochloric acid of molality m. The cell reaction is 1/2 H2 + AgCl -> Ag + H+ + Cl-. The voltages are corrected to hydrogen of 1 atm.

This is a data set to analyse. Hydrogen burns and can explode with air, so nobody builds this cell at home.

## Files

| File | Page | What it holds |
| --- | --- | --- |
| `extract/table-1.csv` | 285 | For each temperature: the number of cells, the ion size a* in angstrom, 100 times the slope beta, the standard voltage in V, its standard deviation in mV, the value of equation 4 in V, and the distance of the two in mV |
| `extract/table-2.csv` | 286 | The voltage E of the cell in V, smoothed by the authors. The rows are the molality m in mol/kg, the columns `E0` to `E90` the temperature in °C |
| `extract/table-3.csv` | 286 | The mean activity coefficient of hydrochloric acid, with the same rows and columns |

`nan` stands for a place that is empty in the paper.

## Two typings

The three tables were typed two times from the page images. The second typist did not see the first typing. `typed-again/` has the second typing, and the two are the same in each number. Both typists were programs that read images. No person has compared the tables with the paper yet. In Table 1 the digits of 0.04 mV at 70 °C are broken in the scan.

## Uncertainty

- The standard deviation in Table 1 is that of the straight line of the authors at m = 0. At 25 °C it is 0.01 mV for 81 cells. It holds the scatter of the cells and no error that they share.
- 34 cells were measured again at 25 °C at the end, and the mean difference from the first value was 0.18 mV (page 284).
- The hydrogen comes in through a jet below the surface, so its pressure there is a little higher. The effect is 0.02 mV at 25 °C, and the authors did not correct for it (page 284).
- Table 7 of the paper (page 288) has the standard voltage at 25 °C from other work: 0.22246, 0.22230, 0.22254 and 0.22239 V. The first three come from the same readings of Harned and Ehlers, calculated by three groups.
- Table 2 is smoothed: the authors calculated it from their lines. So the scatter of its points about a curve says nothing about the scatter of the cells.
- The paper has R = 8.31439 J/(mol K), F = 96493.1 C/mol and 0 °C = 273.160 K. With the constants of today the numbers of the book change by less than 0.03 mV.

## Misprints and misfits

The extract has the numbers as they are printed.

- Table 2, 10 °C and m = 0.02: 0.42853 V does not fit Table 3 and Table 1. With 0.42863 V it does, and the row is then smooth.
- Table 1, 20 °C: equation 4 with its printed coefficients gives 0.225556 V, and the table has 0.22557 V.
