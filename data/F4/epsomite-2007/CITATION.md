# Citation

Encarnación Ruiz-Agudo, J. Daniel Martín-Ramos and Carlos Rodriguez-Navarro, "Mechanism and Kinetics of Dehydration of Epsomite Crystals Formed in the Presence of Organic Additives", *The Journal of Physical Chemistry B* **111**, 41-52 (2007), <https://doi.org/10.1021/jp064460b>, Figure 3a, the curve of the mass. The book reference is `ruizagudo2007`.

## What was measured

About 40 mg of crystals of magnesium sulfate heptahydrate, grown without an additive, were heated in a stream of air. The temperature rose by 5 °C in a minute, up to 500 °C. A balance weighed the sample all the time.

This is a data set to analyse. Do not repeat it in a kitchen: the salt melts in its own water, and the hot melt can spit.

## File

`extract/curve.csv` has 17 points of the curve, from 40 to 360 °C. The masses are in percent of the mass at the start. From 360 to 490 °C the curve is level.

| Column | What it holds |
| --- | --- |
| `temperature_c` | the temperature in °C |
| `by_program_percent` | the reading by a program that finds the middle of the black line in the picture of the page, 500 dots per inch |
| `by_eye_percent` | the reading from the picture of the page with the scale of the axis |
| `mass_left_percent` | the mean of the two, rounded to 0.1; the book prints this one |

## Two readings

The points come from a drawn curve and not from a table. The figure has a second curve, and near a crossing the program took the line that is nearer to the reading by eye. So the two readings are not fully independent. Both were made by programs. No person has read the curve yet.

## Uncertainty

- The two readings differ by at most 0.33 percent of the mass. The difference is largest between 120 and 160 °C, where the curve falls by 0.5 percent for each degree. In the level parts it is at most 0.15.
- The authors give 51.4 ± 1.9 percent for the whole loss, and 42.7 ± 1.5 percent for the first step, which they end near 200 °C. Our curve gives 50.8 percent for the whole, 39.9 percent at 200 °C, and 43.4 percent at 220 °C, where it becomes flatter.
- An error of 0.3 percent in the mass is 0.04 water molecules for each magnesium ion.
- Some crystals can lose a little water in dry air before the heating. The curve does not show it, because the start is set to 100 percent.
