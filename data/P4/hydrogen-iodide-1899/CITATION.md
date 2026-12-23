# Citation

Max Bodenstein, "Gasreaktionen in der chemischen Kinetik. II", *Zeitschrift für Physikalische Chemie* **29**, 295-314 (1899). doi:[10.1515/zpch-1899-2919](https://doi.org/10.1515/zpch-1899-2919). The images of the pages come from the scan of the volume at <https://archive.org/details/sim_zeitschrift_physikalische_chemie_1899_29>.

The book reference is `bodenstein1899` in `refs/bodenstein1899.yaml`.

## What was measured

Hydrogen iodide, HI, in closed glass bulbs falls apart into hydrogen and iodine until a balance is there, and hydrogen and iodine make HI until the same balance is there. The author measured three things over a wide range of temperatures: the balance, the constant of the way apart, and the constant of the way together.

This is a data set to analyse, and nobody should repeat the work at home.

## Units and symbols

- Concentrations count the gas at 0 °C and 760 mm of mercury as 1, so 1 is 1/22.414 mol/L. Times are in minutes.
- The rate law of the paper is dx/dt = k1 (a - x/2)(b - x/2) - k x², with x for HI, a for hydrogen and b for iodine at the start. The constants k1 and k both count the HI. The rate of H2 + I2 → 2 HI, as this book defines it, is half of dx/dt, so its two constants are half of k1 and of k. We checked this with the printed runs: only this reading gives the printed x.
- ξ is the part of the HI that has fallen apart at the balance. K = [H2][I2]/[HI]² = ξ²/(4(1 - ξ)²), and k/K is the constant of the way together that the other two numbers give. Chapter 4 of P4 turns this round: it writes α for ξ, and its K is [HI]²/([H2][I2]), so it multiplies k with K.
- T is t + 273, as in the paper.

## Files

| File | Page | What it holds |
| --- | --- | --- |
| `extract/table-32.csv` | 312 | The temperature, k1 found, k1 from the formula of the author, and k/K |
| `extract/table-21.csv` | 306 | The constant k of the way apart, found |
| `extract/table-10.csv` | 302 | ξ found and ξ from the formula of the author |
| `extract/tables-22-31.csv` | 309, 310 | The 45 runs of the way together: the time in min, a, b, x and k1 |

`nan` stands for a place that is empty in the paper.

## Two typings

Programs that read the page images typed the numbers. Tables 32 and 21 were typed two times, in two sessions, and `typed-again/` has the second copy; the numbers are the same. The constants k1 of the 45 runs were typed two times too, and they are the same. For the columns a, b and x of the runs there is one typing and two other tests: the text layer of the scan, which has most of these numbers, and the rate law, which gives the printed x of 37 runs from the other columns within 1 percent. No person has compared the tables with the paper yet.

## Uncertainty

- The author gives no error for a constant. The runs at one temperature scatter by 3 to 24 percent (standard deviation), and by more than 15 percent at 508, 374 and 326 °C.
- The author says that k1 found and k1 computed agree within the error down to about 356 °C, and that they differ by up to 35 percent below. He names errors of the temperature and the high concentration of iodine at the lowest temperatures as possible reasons (page 311).
- With one weight for each temperature, the line of ln k1 against 1/T gives 165.5 kJ/mol with a standard error of 2.2 kJ/mol. The ratio of k/K to k1 has a trend with a slope of 9 kJ/mol and an error of 2 kJ/mol.

## Misprints and misfits

The extract has the numbers as they are printed.

- Table 32 has 0.000239 for k/K at 302 °C. Tables 21 and 10 give 0.000265.
- The printed averages at 302 and 283 °C are 0.7 percent above and 1.7 percent below the averages of the printed runs. The others agree within 0.6 percent.
- In eight runs the printed k1 is more than 5 percent from the one that the printed a, b, x and time give: one at 427, 393, 374, 356 and 302 °C, and three at 326 °C. `KNOWN` in `fetch.py` has the values. We cannot say which of the numbers is wrong. With the values of `KNOWN` the average at 326 °C is 0.00120 in place of 0.00146.
