# battery-mole

The battery lab of the chapter "Counting by Weighing" of P1 (docs/plan/volumes/P1.md, Section 5.2 and Section 6), in numbers. A current makes hydrogen, a tube with a scale catches it over water, and a reader with a meter, a clock, a thermometer and a scale computes the Avogadro constant. **The readings are simulated. No person has done this lab yet.**

The program puts the Avogadro constant in, makes the readings, adds an error to each, and does the analysis of the reader:

    n(H2) = I t / (2 e N_A)
    V = n R T / (p - p_w)
    N_A = (I t / 2e) / (V_dry / V_m),   V_dry = V (p - p_w)/(1 bar) (298.15 K)/T

Here p is the pressure of the air and p_w the vapour pressure of water. The current falls in a straight line during a run, because a small battery gets tired.

## What is chosen and what is from a table

- The constants are the exact ones of the SI. The molar volume is that of a perfect gas at 25 °C and 1 bar, 24.79 L/mol. The vapour pressure follows the line of Bridgeman and Aldrich in the NIST WebBook, which holds from 273 K to 303 K. One litre of water can hold 0.00078 mol of hydrogen at 1 bar, also from the NIST WebBook.
- The run is a choice: 60 mA for 600 s, at 25 °C and 100 kPa. So are the fall of the current by 8 percent, the standard errors (meter 2 percent, one reading 0.3 mA, clock 2 s, volume 0.1 mL, temperature 2 K, pressure 1 kPa) and the water that takes up hydrogen: 25 mL round the pencil, with a time of 300 s. Nobody has measured them for this book.

The model leaves out oxygen that is dissolved in the water and takes electrons, bubbles that rise beside the tube, a leak in the clay, a difference between the levels of the water, and the room in the tip that the scale does not count.

## Run

```sh
cd sims
go run ./P1/battery-mole -out P1/battery-mole/out
go run ./P1/battery-mole -current 80 -time 450 -out /tmp/tube
```

Flags: `-current` (mA, at most 100), `-fall`, `-time` (s), `-temp` (°C), `-pressure` (kPa), the standard errors `-meter` (percent), `-digit` (mA), `-clock` (s), `-volume` (mL), `-kelvin` (K) and `-kpa` (kPa), the water `-water` (mL), `-solubility` (mol/L), `-slow` and `-wait` (s), `-tables` (10000), `-seed` (2) and `-out` (the output folder). A run that makes more than 5 mL of gas is an error, because the lab stops there.

## Output

- `fill.csv`: the volume in the tube against the time, with no loss, after a wait of 5 minutes, and with no wait.
- `current.csv`: twenty simulated readings of the current.
- `tables.csv`: the results of 10,000 virtual kitchens in 60 bars, for a careful reader, for one who forgets the water vapour, and for one who does not wait.
- `ten.csv`: ten virtual kitchens with other currents, times and weather, for a reader with no meter.
- `summary.json`: the exact run, the error budget, and the mean and the spread of the 10,000.

The first line of each CSV file says `simulated by` and the command.

## Values

With no error the analysis gives back 6.02214076e23. The run has 36.0 C, 1.8656e-4 mol of hydrogen, 4.62 mL dry and 4.78 mL over water. The budget is 2.1 percent for the volume, 2.0 for the current, 1.1 for the temperature, 1.0 for the pressure and 0.3 for the time, together 3.3 percent. The 10,000 kitchens have the mean 6.027e23 and a spread of 3.3 percent. With the vapour forgotten the mean is 3.1 percent lower. With no wait it is 10 percent higher.

## Tests

- With no error the result is the Avogadro constant, for many currents, times and kinds of weather.
- The vapour pressure is that of the table at 20 °C and 25 °C, and the numbers of the worked example of the chapter come out.
- The spread of the virtual kitchens agrees with the budget from the formulas.
- The forgotten vapour moves the result by its share of the pressure, and the water takes up no more than it can hold.
- `out/` is what the program writes now, and bad flags give an error.
