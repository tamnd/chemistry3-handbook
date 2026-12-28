# Citation

Maria Rute de Amorim e Sá Ferreira André and Paulo Sérgio de Brito André, *Classroom fundamentals: measuring the Planck constant*, Science in School 28, 2014, <https://scienceinschool.org/article/2014/planck/>. The key in `refs/` is `andre2014`.

The file `extract/diode-colours.csv` has four diodes with clear caps. The column `wavelength_nm` is the wavelength of the strongest light. The column `first_glow_V` is the voltage at which the straight part of the curve of current against voltage, drawn back, meets zero current. `typed-again/` has the second typing. Both typings were made by an AI agent on 2026-12-28, and `fetch.py` finds the four rows on the page. No person has compared them yet.

## Test against the source

The page draws a line of the voltage against the frequency and gets Planck's constant as 6.6704e-34 J s, 0.7 percent too large. `fetch.py` makes the same line from the four rows and gets the same result to three digits.

## Uncertainty

The page calls the values typical and gives no spread. A class raises the voltage in steps of 0.05 V, so a voltage may be wrong by a few hundredths of a volt. The light of a diode is a hump about 25 nm wide, and the wavelength is its middle. One step of 0.05 V at the blue diode moves the slope of the line by 8 percent.
