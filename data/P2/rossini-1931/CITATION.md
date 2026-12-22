# Citation

Frederick D. Rossini, "The heat of formation of water", *Bureau of Standards Journal of Research* **6**, 1-35 (1931). doi:[10.6028/jres.006.001](https://doi.org/10.6028/jres.006.001).

Frederick D. Rossini, "The heat of formation of water and the heats of combustion of methane and carbon monoxide. A correction", *Bureau of Standards Journal of Research* **7**, 329-330 (1931). doi:[10.6028/jres.007.017](https://doi.org/10.6028/jres.007.017).

The book references are `rossini1931` and `rossini1931b` in `refs/`.

## What was measured

Hydrogen burned in oxygen, or oxygen in hydrogen, in a glass vessel under 3.7 kg of water. The water warmed by about 3 K. The amount of the reaction comes from the mass of the water that formed, about 2.85 g in each run. Other runs with an electric heater and the same rise of the temperature gave the heat capacity of the calorimeter. All energies are in the international joule of 1931.

## Files

| File | Page | What it holds |
| --- | --- | --- |
| `extract/calibration.csv` | 22 and 25 | Tables 1 and 3, the 16 runs with the heater: the rise (K), the mean temperature (°C), current, voltage, time, energy, the mass of water in the can, the heat capacity (J/K), its corrections to 25 °C or 30 °C and to 3700 g of water, and the corrected value |
| `extract/combustion.csv` | 23, 24 and 26 | Tables 2 and 4, the 18 runs with the flame: the rise, the mean temperature, the water in the can, half of the water formed, the heat capacity, the pressure of the air (mmHg), the total energy, the energies of the gases, the vapour and the spark, the energy of the reaction (J), the amount of water (mol), the heat of one mole (J/mol), its corrections to 25 °C and to 1 atm, and the corrected value |

The column of the temperature reading `R` is left out, and so is the one of the correction of the rise. Set 1 is from January 18 to March 1, 1930, near 25 °C. Set 2 is from the four weeks after April 19, 1930, near 30 °C. In a run with one letter hydrogen burned in oxygen. In a run with two letters oxygen burned in hydrogen. The energies `gas_J`, `vapour_J` and `spark_J` are to be taken off the total.

**Do not use `to_1atm` and `Q25`.** In the paper of 1931, volume 7, the author withdrew the correction to 1 atm. The right value at 25 °C is `Q` plus `to_25C`.

## Two typings

The four tables were typed two times from the page images. The second typist did not see the first typing. `typed-again/` has the second typing, and the two are the same in each number. Both typists were programs that read images. No person has compared the tables with the paper yet.

## Uncertainty

- The author gives 285,775 J/mol with ± 40 J/mol. This is twice a standard error, 34, made a little larger for errors of the system.
- The nine runs of set 1 have the mean 285,756 with a standard deviation of 55, and those of set 2 the mean 285,788 with 30, both without the correction to 1 atm.
- All runs of one set share the mean heat capacity of the set. Its standard error is 0.006 percent in set 1 and 0.005 percent in set 2, or 18 and 14 J/mol. The scatter of the runs does not show it.
- The mean heat capacity of set 2, 15,720.9 J/K with the standard error 0.8, gives run S-1 the weight of one third, after a footnote to Table 3 of the paper. The plain mean of the five runs is 15,720.3 J/K, with 1.1.
- The joule of 1931 is not the joule of today, and the author took 1.0004 for the ratio. Circular 459 of the bureau (1947, `nbs1947`) gives 1.000165.

## Misprints and misfits

The extract has the numbers as they are printed.

- Calibration, run 1: the correction for the mass of water is -39.20. The mass and the last column need -89.20.
- Calibration, run 5: current times voltage times time is 2.3 J less than the energy.
- Calibration, run 9: the energy is 42,717.4. The rise and the heat capacity need 43,717.4. The time, 660.36 s, would then have to be 660.86 s.
- Calibration, run 13: the correction for the mass of water is -0.34. The mass and the last column need -0.84.
- Combustion, run G: the total and the corrections give 44,312.5 for the reaction, and the print has 44,313.1.
- Combustion, run DD: the heat capacity of the row is 1.2 J/K more than the mass of the water gives.
- Combustion, run S-CC: the heat capacity is 15,617.9. The rise and the total need 15,717.9.
- Combustion, runs S-D, S-E and S-BB: the parts give 285,836, 285,769 and 285,767 for the last column, and the print has 285,833, 285,768 and 285,769.
