# Citation

Thomas Andrews, "On the Continuity of the Gaseous and Liquid States of Matter" (the Bakerian Lecture), *Philosophical Transactions of the Royal Society* **159**, 575-590 (1869). Read in *The Scientific Papers of the Late Thomas Andrews*, Macmillan, London 1889, pages 296 to 317, <https://archive.org/details/cu31924012212019>. The print of 1869 was not seen. The book reference is `andrews1869` in `refs/`.

## What was measured

Carbon dioxide stood in a narrow glass tube over mercury, and a steel screw pressed on it. A second tube beside it held air. Andrews read the volume of both, and he took the pressure from the volume of the air. This is a data set to analyse. Nobody should copy the experiment: one of his tubes burst.

## Files

| File | Pages | What it holds |
| --- | --- | --- |
| `extract/isotherms.csv` | 305 to 311 | Tables I to VI, 67 readings. `table`: the number of the table. `t_name_C`: the temperature of the table in the text, 13.1, 21.5, 31.1, 32.5, 35.5 and 48.1 °C. `p_atm`: the pressure in atmospheres from the air gauge. `t_air_C`: the temperature of the air. `contraction`: how many times the gas is smaller than at the same temperature under one atmosphere (1/δ in the paper). `t_C`: the temperature of the carbon dioxide. `volume`: its volume in parts, of which the gas fills 17,000 at 0 °C and 760 mm |

## Two typings

The first typing was made from the page images. The second one, in `typed-again/`, was made by columns from enlarged parts of the images. They are the same in each number. Both typists were programs that read images. No person has compared the tables with the book yet. In Table III the last contraction is printed "8/85.19". This is a slip for 1/85.19.

## Uncertainty

- Andrews gives no error. Volume and contraction are two forms of one reading, and they agree within 0.1 %. The factor between them is 17,000 (1 + 0.0037 t). In Table III at 79.92 atm the volume is 49.4 in print and 49.5 from the contraction.
- *The pressure is that of an air gauge.* Andrews knew that air is not an ideal gas, had no good numbers for it, and left the pressures without a correction (pages 301 and 302). With the volumes of nitrogen and oxygen in `data/P3/real-gases`, air at 11 °C is 1.5 % smaller than an ideal gas there, so his 48.89 atm are 48.1 atm. NIST has 47.95 atm for the boiling at 13.1 °C.
- The gas held about 1 part of air in 500 (page 306). So the pressure climbs a little along the line where it should be flat, from 48.89 to 49.15 atm over the first two thirds of the line (page 306), and to 50.15 atm at its end.
