# Citation

Farrington Daniels and Elmer H. Johnston, "The thermal decomposition of gaseous nitrogen pentoxide. A monomolecular reaction", *Journal of the American Chemical Society* **43**, 53-71 (1921). doi:[10.1021/ja01434a007](https://doi.org/10.1021/ja01434a007).

The book reference is `daniels1921` in `refs/daniels1921.yaml`.

## What was measured

Nitrogen pentoxide, N2O5, falls apart in a closed glass vessel at a constant temperature, and the pressure rises. The authors read the pressure at many times and computed the pressure p of the pentoxide that had reacted. A first-order reaction has k = ln((Pi - p1)/(Pi - p2))/(t2 - t1) with the same k in each interval. Pi is the pentoxide at the start.

This is a data set to analyse. Do not make N2O5: it is a strong oxidizer, and the brown gas that it gives is toxic.

## What was read and what was computed

- The pressures of Table II are not single readings. The authors drew a curve through their readings and took the pressure from it at even times (page 56).
- The clock started when the bulb went into the warm bath. The authors say that only differences of the times have a meaning (page 56).
- The start pressure Pi was never read. The authors computed it from the end pressure (pages 58 and 59), with the constant of the balance of N2O4 and NO2 from older work: 0.00123 per mmHg at 55 °C for N2O4 over NO2 squared, or 813 mmHg the other way round. So a constant that is computed from Pi and the end pressure only gives this number back.
- The pentoxide p that has reacted was read from a second drawn curve, with the same constant (page 60).

## Files

| File | Page | What it holds |
| --- | --- | --- |
| `extract/rate-constants.csv` | 70 | Computed by `fetch.py` from Table VI: the temperature, the average k in 1/s, its standard error, the number of runs, and 1 where solid pentoxide was present |
| `extract/run-11.csv` | 62 | Table II, run 11 at 35 °C: the time in min, the pressure, its rise, the pentoxide that has reacted (mmHg), and 1000 k in 1/min |
| `extract/run-26.csv` | 63 | The same for run 26 at 55 °C |
| `extract/table-2-averages.csv` | 62 to 64 | Pi and the average of 1000 k for each of the 14 runs |
| `extract/table-6.csv` | 70 | k in 1/min for each run in the average, and the average |
| `extract/table-7.csv` | 71 | k at each temperature, observed and from the equation of the authors |

`nan` stands for a place that is empty in the paper, and `inf` for the end of a run. The paper gives k for a minute, and `rate-constants.csv` for a second.

## Two typings

The five tables were typed two times from the page images. The second typist did not see the first typing and did not use the text layer of the scan, which has many errors. `typed-again/` has the second typing, and the two are the same in each number. A program then gave both the same names for the columns and `nan` for the empty places. Both typists were programs that read images. No person has compared the tables with the paper yet.

## Uncertainty

- The authors read the pressure to about 1 mm of mercury and the time to 1 or 2 s, and kept the temperature to 0.03 °C (page 65).
- `u_per_s` is the standard error of the average, from the scatter of the two or three runs. With so few runs it is itself uncertain by a half or more. The runs at one temperature differ by up to 16 percent at 35 °C.
- The value at 0 °C comes from one run with solid pentoxide in the vessel. The authors say that such values are less accurate, and they give no error, so `u_per_s` is `nan`.
- With one weight for each temperature, the line of ln k against 1/T gives 103.1 kJ/mol with a standard error of 0.5 kJ/mol. The authors have 24,700 cal/mol, which is 103.3 kJ/mol.

## Misprints and misfits

The extract has the numbers as they are printed.

- Table VI has 0.00801 for one run at 25 °C. Table II has 0.00201 for that run, and only 0.00201 gives the printed average 0.00203. `rate-constants.csv` uses the average.
- Run 11: the constants at 240 and 280 min do not follow from the printed p. With p = 259.9 at 240 min in place of 260.9 both do.
- Run 26: at 9 min the rise, 207.7, does not follow from the pressure 539.8. With 539.0 it does.
- Run 25 at 65 °C, with 345.0, is not in the average of the authors.
