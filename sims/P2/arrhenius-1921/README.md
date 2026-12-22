# arrhenius-1921

The published rates of the data lab `lab:fas-n2o5` of P2, Chapter 6: the reaction N2O5 -> 2 NO2 + 1/2 O2 in the gas, measured by Farrington Daniels and Elmer H. Johnston (1921, doi 10.1021/ja01434a007). The program does the steps of the data lab: the order from the readings, k at each temperature, and the activation energy with its uncertainty.

Nothing here is simulated. The program reads the tables of `data/P2/daniels-johnston-1921/extract/`. **Those tables were typed two times by programs that read the images of the pages, and the two typings agree. No person has compared them with the paper yet.** This is a data set to analyse. Do not make N2O5.

## What it computes

- **The order within a run.** For run 26 at 55 °C and run 11 at 35 °C it fits a line to ln c and a line to 1/c against the time, where c is the pressure of the N2O5 that is left. It gives the part of the spread that each line misses. It also takes the rate between neighbouring readings and fits ln(rate) against ln c; the slope is the order.
- **The order between the runs.** With the order n, the average k of a run goes as the pressure at the start to the power n - 1. The program fits one slope to the 14 runs, with one intercept for each temperature.
- **The activation energy.** It fits ln k against 1/T for the six temperatures of Table VI. Each temperature has the same weight, because the paper gives no error at 0 °C and the standard errors of two or three runs are themselves not certain. The error of the line comes from the scatter about it.
- **A prediction for each temperature** from the other five, with the error of the line and the scatter of one point.

All errors are standard errors. They hold the scatter and nothing else. The error of a fit of one run leaves out the largest part: 1 mmHg more or less in the pressure of the start moves k of run 26 by 2 percent, and the fit states 0.3 percent. Run 11 gives 0.0074 per min with all its readings and 0.0077 with those until four fifths have reacted.

## Run

```sh
cd sims
go run ./P2/arrhenius-1921 -out P2/arrhenius-1921/out
go run ./P2/arrhenius-1921 -leave 0 -out /tmp/without-0
```

Flags: `-data` (the folder with the tables; the default holds when you start in `sims/`), `-leave` (a temperature in °C that the fit leaves out and then predicts) and `-out` (the output folder).

## Output

- `run-26.csv` and `run-11.csv`: the time in min, the N2O5 that is left in mmHg, ln of it and its line, 1 over it and its line.
- `fourteen-runs.csv`: the temperature, the run, the pressure at the start, the average of 1000 k in 1/min, and k over the mean of its temperature.
- `arrhenius.csv`: 1000/T, k in 1/s, ln k, the line and the residual.
- `leave-one-out.csv`: for each temperature the activation energy without it, the predicted k, the factor of one standard error, and the k of the paper.
- `summary.json`: the numbers of the next section.

The first line of each CSV file has the command. `out/` has the output of the first command above.

## Values

| What | This program | The paper |
| --- | --- | --- |
| k of run 26 at 55 °C, 1/min | 0.0900 ± 0.0003 | 0.0909, the average of the intervals |
| k of run 11 at 35 °C, 1/min | 0.00737 ± 0.00006 | 0.00754, the average of the intervals |
| Spread that the line of ln c misses, runs 26 and 11 | 0.01 % and 0.12 % | |
| Spread that the line of 1/c misses | 16 % and 9 % | |
| Order from the differences | 1.03 ± 0.01 and 1.09 ± 0.02 | 1 |
| Order from the pressures at the start, 14 runs | 0.95 ± 0.02 | 1 |
| Activation energy, kJ/mol | 103.1 ± 0.5 | 103.3 (24,700 cal/mol) |
| k at 0 °C from the other five, 1/s | 7.5e-7, within a factor of 1.08 | 7.87e-7 |

The orders are more than two of their errors away from 1, because those errors hold the scatter only. An error in the pressure of the start bends all the late points of a run in the same way. The order 0.95 leans on run 25, with 33 mmHg at 65 °C, which the authors left out of their average; without it the order is 0.96 ± 0.03.

## Tests

- The six temperatures give 103.1 ± 0.5 kJ/mol, and the value of the authors is inside one standard error.
- The five upper temperatures give k at 0 °C inside one standard error of the prediction.
- Runs 26 and 11 give the k and the errors of the table above. The line of 1/c misses more than 50 times as much as the line of ln c. The order is 1 within 0.1.
- The averages of Table VI follow from its runs, except one: 0.00801 at 25 °C is a misprint for 0.00201.
- Made-up data with a known activation energy come back, to 1e-9 with no scatter. With 5 percent of scatter the mean of 4000 fits is right, and the stated error is the spread of the fits.
- Made-up runs of order one and two give 1 and 2.
- `out/` is what the program writes now, and bad flags give an error.
