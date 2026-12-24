# Citation

S. Woyke, H. Brugger, M. Ströhle, T. Haller, H. Gatterer, T. Dal Cappello and G. Strapazzon, "Effects of Carbon Dioxide and Temperature on the Oxygen-Hemoglobin Dissociation Curve of Human Blood: Implications for Avalanche Victims", *Frontiers in Medicine* **8**, 808025 (2022). doi:[10.3389/fmed.2021.808025](https://doi.org/10.3389/fmed.2021.808025). The book reference is `woyke2022`.

## What was measured

The blood of 15 women and 15 men, all healthy and with a mean age of 30.6 years. A thin film of whole blood lay under a gas. The pressure of oxygen went from 140 mmHg down to zero, and each minute the instrument read the share of the seats that were taken. The half pressure and the Hill number describe each curve.

- `extract/baseline.csv`: the means and the standard deviations at 37 °C and 40 mmHg of carbon dioxide, from the section "Results".
- `extract/warm-and-co2.csv`: Table 3 of the paper, the half pressure that the authors computed from their fit for some temperatures and pressures of carbon dioxide.

## Uncertainty

- The number behind ± is the standard deviation between people, and not the error of one measurement.
- The mean of all 30 people, 27.1 mmHg, is in the paper. The standard deviation of all 30, 2.6 mmHg, and the mean Hill number 2.55 ± 0.15 are our calculation from the two groups.
- The paper does not give the points of each curve. A curve that we draw comes from the half pressure and the Hill number with the equation of Hill. Such a curve is good near the middle and less good at its two ends.
- The numbers of `warm-and-co2.csv` are a calculation of the authors and not a measurement at these temperatures.
- The people were young and healthy, and their blood came from a vein. The numbers are no help for a value on a monitor.
