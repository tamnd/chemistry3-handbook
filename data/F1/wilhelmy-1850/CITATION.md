# Citation

Ludwig Wilhelmy, "Ueber das Gesetz, nach welchem die Einwirkung der Säuren auf den Rohrzucker stattfindet", *Annalen der Physik* 157 (1850), 413-428 and 499-526, Table III. DOI <https://doi.org/10.1002/andp.18501571106>.

The table was read in the English excerpt of Henry M. Leicester and Herbert S. Klickstein, *A Source Book in Chemistry, 1400-1900* (Harvard University Press, 1952), which Carmen Giunta put on the page <https://web.lemoyne.edu/~giunta/wilhelmy.html>. Nobody has compared the numbers with the pages of 1850.

The book references are `wilhelmy1850` and `leicester1952` in `refs/`.

## What was measured

A sugar solution of 10 g and 2 g of nitric acid (specific gravity 1.2042) stood in a tube of 150 mm. Cane sugar turns the plane of polarized light to the right. The two sugars that form from it with water turn it to the left. An instrument shows the turn at any moment, and nobody takes anything out of the tube.

This is a data set to analyse. Do not do the experiment: nitric acid of this strength burns skin and eyes.

## Files

| File | What it holds |
| --- | --- |
| `extract/run.csv` | The 20 readings. `t_min`: minutes after the mixing at 8 o'clock. `rotation_deg`: the turn of the light in degrees, to the right with plus. `printed_log`: the logarithm of the start over the sugar that is left, for the ten rows where the table has it. `temperature_C`: the temperature where the table has it. `nan` stands for an empty cell |

The first row is the turn before the acid came in. We give it the time 0.

## The end of the turn

Wilhelmy did not wait for the end. He writes the end as $-m$ times the turn at the start, with $m = 0.3966$ at the temperature of the start, 0.3846 at the warmest hour and 0.404 at the last reading. With 0.3966 the end is $-18.54$ degrees. This number is computed. Nobody read it in this run.

## Uncertainty

- The paper gives no error. All readings are whole quarters of a degree, so a reading alone is not better than about 0.1 degree.
- The room was not kept at one temperature. It was at 15.5 °C at the start, at 18 °C after five and a half hours, and at 14.5 °C at the end. The reaction is faster in the warm hours.
- `fetch.py` computes the logarithms from the readings again. For the first two hours they fit the eight values of the paper to 0.0003, with $m = 0.3966$. The ten printed logarithms lie between those for $m = 0.3846$ and $m = 0.404$, or not more than 0.001 away.
- The paper prints 18 values for the 19 intervals of the table. The one that is missing is that of 120 to 150 min.
