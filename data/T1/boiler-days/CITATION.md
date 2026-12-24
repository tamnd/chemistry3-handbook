# Citation

**Made up.** Nobody measured this boiler, and no gas was burned for the set. A small model gives the numbers, and each reading then gets a small error of chance. Cite the set as "our own model of a boiler, Chemistry 3.0, data set boiler-days". Do not use it as evidence about a real boiler.

We looked for an open set of readings of a boiler with oxygen, smoke, room and gas day by day, and found none that we could use.

## What it is

A gas boiler in a house on 120 days of a winter: the day, the oxygen in the dry smoke in percent, the temperature of the smoke and of the room in °C, and the gas of the day in m³. `extract/boiler-days.csv` has 120 rows.

The model: up to day 46 the oxygen is about 7.5 percent, and from day 47 on about 3.5 percent, because a technician changed the air. The smoke begins at 143 °C and gets warmer by 0.11 K a day, and with the new air it is 6 K colder. The house takes the same heat for each degree between inside and outside. The gas follows from this heat and from the loss of the smoke. The weather outside is chance around a curve with its coldest days in the middle, and it is not in the table. The heats behind the rule for the loss are those of the NIST Chemistry WebBook (<https://webbook.nist.gov/chemistry/>).

`fetch.py --check` makes the table again and tests the sums of the lab `lab:enr-chimney`.

## Uncertainty

The errors of chance have a standard deviation of 0.15 percent of oxygen, 1.2 K for the smoke, 0.6 K for the room and 0.25 m³ of gas, before the numbers are rounded. The seed of the program is fixed, so the table is always the same. All these numbers are chosen.
