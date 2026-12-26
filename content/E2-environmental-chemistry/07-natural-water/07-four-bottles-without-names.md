---
title: Four Bottles Without Names
---

**Not yet tested by a person.** The numbers below are measured and come from an old report. Our own answers at the end are computed. No reader has done this lab for us yet.

## The question

Four bottles stand on a table, and rain has washed the labels off. All we have is the analysis of each. The waters come from four rivers on three continents. Which rock did each of them meet? And can you trust the numbers?

::: lab lab:rvr-four-rivers (Four waters, four rocks) {kind=data data=A1/rivers-1963}

**The data.** Four analyses from a report of the US Geological Survey [@livingstone1963]. All numbers are milligrams in a litre. "Na + K" means that the laboratory gave one number for both. An empty place means that the table has no number.

| Ion | Bottle 1 | Bottle 2 | Bottle 3 | Bottle 4 |
| --- | ---: | ---: | ---: | ---: |
| calcium | 6 | 55.7 | 266 | 10.9 |
| magnesium | 0 | 4.8 | 39 | 2.3 |
| sodium | 1.5 | | 48 | 40 |
| potassium | 0.8 | | 3.2 | 2.8 |
| Na + K | | 1.2 | | |
| hydrogencarbonate | 12 | 176 | 102 | 42.4 |
| sulfate | 5 | 13.2 | 733 | 2 |
| chloride | 3.5 | 0.95 | 59 | 61.6 |
| nitrate | 0 | | 0.7 | 0.1 |

You need paper, a pencil and a calculator. It takes about an hour.

1. **Look first.** Before you compute: which bottle has the least in it, and which one the most?
2. **Into charges.** Turn each number into millimoles of charge. For "Na + K" take the molar mass of sodium. Divide calcium by 20.04, magnesium by 12.15, sodium by 22.99, potassium by 39.10, hydrogencarbonate by 61.02, sulfate by 48.03, chloride by 35.45 and nitrate by 62.00.
3. **Do they close?** Add up both sides for each bottle, and give the gap in percent of all the charge.
4. **The largest pair.** Which plus ion and which minus ion are the largest in each bottle? Name the rock with the help of @fig:rvr-four-rocks.
5. **A finer look.** In Bottle 3, take away as much calcium and magnesium as belongs to the sulfate. How much of the two is left together, and how much hydrogencarbonate is there for it?
6. **Hardness.** Give the hardness of each bottle in mg/L of $\ce{CaCO3}$ (@ex:rvr-hardness).
7. **The acid test.** A litre of rain with pH 4.3 has 0.050 mmol of $\ce{H+}$. How many litres of it could a litre of each bottle take up, until its hydrogencarbonate is gone?
8. **How sure are you?** Which of your four rocks would you bet on, and for which one would you like to have one more number? Which number?

:::

## What we found

Do your own work first.

*The charges*, in millimoles in a litre:

| | Bottle 1 | Bottle 2 | Bottle 3 | Bottle 4 |
| --- | ---: | ---: | ---: | ---: |
| calcium | 0.30 | 2.78 | 13.27 | 0.54 |
| magnesium | 0.00 | 0.40 | 3.21 | 0.19 |
| sodium and potassium | 0.09 | 0.05 | 2.17 | 1.81 |
| *all plus* | *0.39* | *3.23* | *18.65* | *2.54* |
| hydrogencarbonate | 0.20 | 2.88 | 1.67 | 0.69 |
| sulfate | 0.10 | 0.27 | 15.26 | 0.04 |
| chloride | 0.10 | 0.03 | 1.66 | 1.74 |
| *all minus* | *0.40* | *3.19* | *18.61* | *2.48* |
| gap in percent | −1.8 | 0.6 | 0.1 | 1.4 |

All four close within 2 percent. For Bottle 1, which is thin, this is good.

*Bottle 2* is limestone: calcium and hydrogencarbonate, nearly one to one. It is the Rhine at Basel. The analysis is from 1837.

*Bottle 3* is gypsum: calcium and sulfate. When the sulfate has taken its 15.26 mmol from calcium and magnesium together, 1.22 mmol are left for 1.67 mmol of hydrogencarbonate, so some limestone or dolomite is in it as well. The 2 mmol of sodium with 1.7 of chloride are rock salt. It is the Pecos near Guadalupe in New Mexico.

*Bottle 4* is rock salt: 1.74 mmol of sodium and 1.74 mmol of chloride, one of each. It is the Mun in Thailand. The ions say that there must be salt somewhere in its land. We have not looked at a map of the rocks there, and you can check it.

*Bottle 1* is the one to doubt. It is so thin that it can only have met something slow. It is the Glomma in Norway, from a land of hard old rock. But from the ions by themselves you cannot see feldspar in it, for calcium is far ahead of sodium. A little limestone, or a calcium feldspar, would do the same. The missing number is the dissolved silica.

*Hardness:* 15, 159, 825 and 37 mg/L.

*The acid test:* 4, 58, 33 and 14 litres. So the hardest water does not have the largest buffer. Gypsum makes a water hard and gives it no hydrogencarbonate.

*What the data rule out.* "A river with many ions has much limestone." Bottle 3 has five times as many ions as Bottle 2 and less hydrogencarbonate.

*What they do not tell.* One bottle is one day or one year. The Rhine of 1837 is not the Rhine of 2026. And a sum that closes can have been made to close (@sec:rvr-balance-lies): "Na + K" in one number smells of it.
