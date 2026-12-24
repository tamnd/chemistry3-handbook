# Citation

Thomas B. Douglas, Anne F. Ball and Defoe C. Ginnings, "Heat Capacity of Liquid Mercury Between 0° and 450° C; Calculation of Certain Thermodynamic Properties of the Saturated Liquid and Vapor", *Journal of Research of the National Bureau of Standards* **46**, 334-348 (1951), Research Paper 2204. doi:[10.6028/jres.046.038](https://doi.org/10.6028/jres.046.038).

The book reference is `douglas1951` in `refs/douglas1951.yaml`.

## What was measured, and what was computed

The authors dropped hot capsules of mercury into an ice calorimeter and measured the heat, from 0 to 450 °C. The enthalpy and the heat capacity of the liquid in Tables 3 and 4 come from these heats. The values below 0 °C and above 450 °C are extrapolated.

The rest of the three tables is computed. The authors took the entropy of the vapour from the mass of the atom and Planck's constant. They took the vapour pressure near the boiling point from the equation of Beattie, Blaisdell and Kaminsky (equation 19). The entropy of the liquid in Table 5 comes from these two and from the heats. So Table 5 is no test of the formula for the gas.

The two numbers from the cold are not in this calculation. The authors quote them on page 344 from the heat capacities of the solid by other people.

## Files

| File | Page | What it holds |
| --- | --- | --- |
| `extract/table-3.csv` | 342 | Table 3: enthalpy of the liquid and the vapour above the liquid at the triple point, heat of vaporization, all in cal/mol; pV/(RT) of the vapour |
| `extract/table-4.csv` | 342 | Table 4 in part: the heat capacity of the liquid under its own vapour, and at constant pressure, in cal/(mol K) |
| `extract/table-5.csv` | 342 | Table 5 in part: entropy of the liquid and the vapour in cal/(mol K), vapour pressure in mmHg |
| `extract/numbers.csv` | 338, 344 | Equation 19 for the boiling temperature against the pressure, its slope, the gas constant of the authors, and the two entropies from the cold |

We left out the columns for C_v of the liquid, C_p of the vapour and the free energy.

## Units

One mole is one gram-atom here. The calorie is 4.184 J: with it the gas constant of the authors, 1.98719 cal/(mol K), is 8.3144 J/(mol K). Temperatures are on the International scale of that time, in °C.

## A printing error in the paper

Table 3 gives 14961.3 cal/mol for the heat of vaporization at 420 °C. The difference of the two enthalpies beside it is 14061.3. The files keep the printed number.

## Two typings

The tables were typed two times from an image of page 342, the first time row by row and the second time column by column. The same program typed both, and it knew the first typing. It then compared the typing with the image once more. No person has compared the tables with the paper yet. `fetch.py --check` compares the two typings and tests the columns against each other.

## Uncertainty

This is what the authors say, as we understand them.

- The probable error of the mean is about 0.02 percent for the enthalpy and 0.1 percent for the heat capacity (page 343). The heat capacity can be uncertain by up to 0.3 percent between 25 and 425 °C, and by more outside.
- The vapour pressure at the boiling point has 0.03 percent (page 344).
- The entropy of the liquid at the triple point is not uncertain by more than very few hundredths of a calorie, if equation 19 is as good as its authors say (page 344).
