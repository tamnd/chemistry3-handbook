# Citation

James Prescott Joule, "On the Mechanical Equivalent of Heat", *Philosophical Transactions of the Royal Society* 140 (1850), 61-82. It was read in *The Scientific Papers of James Prescott Joule*, volume I (The Physical Society, London, 1884), pages 298 to 328, in the scan <https://archive.org/details/scientificpapers01joul>. The book reference is `joule1850` in `refs/`.

## What was measured

Two lead weights fell about 63 inches, twenty times in each experiment. A cord joined them to a paddle wheel of brass in a copper vessel with water. A thermometer showed the temperature of the water before and after the 35 minutes of one experiment. Before or after each experiment everything was done once more with the wheel at rest, to see what the air of the room did to the vessel.

## Files

| File | What it holds |
| --- | --- |
| `extract/water.csv` | Table I, the 40 experiments with water. `fall_in`: the sum of the 20 falls in inches. `air_F`, `start_F`, `end_F`: the mean temperature of the air, and that of the apparatus before and after, in °F. `rest_air_F`, `rest_start_F`, `rest_end_F`: the same for the trial with the wheel at rest |
| `extract/five-series.csv` | Table IX, the result of each of the five series: `experiments` is the number of them, `in_air_ft_lb` the work in foot-pounds that warms one pound of water by 1 °F, `in_vacuo_ft_lb` the same after a correction for the lift of the air on the weights |

## How the numbers were read

The text of the scan was made by a machine, and it has gaps and wrong signs. Of the 280 numbers of `water.csv`, 253 stand in that text as they are here. Each of the others was put right with the two columns that the table prints as well, the gain of temperature and the difference to the air. All 80 rows fit these two columns within the last digit. The five means of the table come out of our file as the paper prints them. Nobody has compared the numbers with the picture of the page.

## Uncertainty

- Joule could read 1/200 of a degree Fahrenheit. In one experiment the rise is about 0.56 °F, so one reading alone gives an error of about 1 percent.
- With his correction for the room the 40 rises have a mean of 0.5631 °F and a standard deviation of 0.009 °F. The mean has an uncertainty of 0.0014 °F, or 0.3 percent.
- The scatter does not show an error that is the same in all experiments: the scale of the thermometer, the heat capacity of the vessel, the friction of the pulleys, the noise. Joule took off 0.7 percent of the weight for the pulleys.
- The number of today for 1 g of water at this temperature is 4.19 J/K. His is 4.16, and 0.6 percent less.
