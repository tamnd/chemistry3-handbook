# Citation

**Made up.** Nobody measured this kettle, and no water was boiled for the set. A small model gives the curve, and each reading then gets a small error of chance. Cite the set as "our own model of a kettle, Chemistry 3.0, data set kettle". Do not use it as evidence about a real kettle.

## What it is

A kettle with 1 kg of water, read every 10 s for 7 minutes: the time, the electrical power, the temperature of the water and the mass of the water that is left. `extract/kettle.csv` has 43 rows.

The model: the water starts at 15 °C, and the kettle itself takes 0.50 kJ for each kelvin. Electricity comes in with 2.20 kW. The outside loses 1.5 W for each kelvin above a room of 20 °C. At 100 °C what is left of the power turns water into steam. The heat of boiling, 2256.5 kJ/kg, is the row for 100 °C of the data set `water-steam`, computed from the IAPWS release R7-97(2012) (book reference `iapws2012`, <https://iapws.org/technical-guidance/release/IF97-Rev.download>). The switch that ends the boiling in a real kettle is left out, because the lab asks what the boiling costs.

`fetch.py --check` makes the table again and tests the sums of the lab `lab:enf-kettle`.

## Uncertainty

The errors of chance have a standard deviation of 0.01 kW, 0.2 K and 0.5 g, before the numbers are rounded. The seed of the program is fixed, so the table is always the same. All these numbers are chosen.
