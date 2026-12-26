# Citation

**Computed, not measured.** The numbers come from our own program, `fetch.py`. It uses the formulas and the coefficients of the industrial formulation for water and steam, release R7-97(2012) of the International Association for the Properties of Water and Steam (book reference `iapws2012`, <https://iapws.org/technical-guidance/release/IF97-Rev.download>). Cite the formulas with that release, and the set as "computed for Chemistry 3.0 from IAPWS R7-97(2012), data set water-steam".

## What it is

Water and steam at the edge between the two, from 5 to 200 °C in steps of 5 K: the pressure, the volume of 1 kg of the liquid and of the steam, the specific enthalpy of both, and the difference, which is the heat of boiling. `extract/water-steam.csv` has one row for each temperature. The enthalpy is counted from liquid water at the triple point, 0.01 °C.

`fetch.py --check` compares the program with the test values that the release prints, and the table with the program.

## Uncertainty

The digits of the table are those of the formulas. The release says how far the formulas are from the measurements behind them. For the sums of the chapter this distance does not matter, because the chapter rounds more.
