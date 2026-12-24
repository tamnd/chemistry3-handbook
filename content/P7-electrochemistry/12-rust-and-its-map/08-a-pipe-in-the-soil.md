---
title: A pipe in the soil
---

**A lab on paper.** You need the tables below and a spreadsheet, or a calculator and an hour. A program typed the readings from pictures of the printed pages and tested them against the sums that the report prints. No person has compared them with the paper yet.

## The question {#sec:pou-lab-question}

How many grams of iron did a pipe lose in seven years, if all that you have is a current that somebody read every few months? And which pipe sits in which field of the map?

The pipes are those of the opening. Each was 35.5 cm long, of black iron pipe with 3.8 cm inside, closed with rubber caps. Outside each had 464.5 cm² of iron in the soil, 0.92 m deep. Sixteen of them lay at each of four sites, and some came out after 1, 2, 4 and 7 years [@schwerdtfeger1971].

::: lab lab:pou-pipe-in-the-soil (Grams from a current) {kind=data data=P7/soil-1971 materials=none}

These are the readings of two pipes. F8 lay at Berwick Lock, C8 at Sardis Dam. $E$ is against a half cell of copper and copper sulfate, and $I_0$ is the current of rust of the whole pipe, computed by the author from the two bends of each curve. One day number is corrected: the report prints 2180 for F8, and its dates give 2107.

| F8, day | $E$, V | $I_0$, mA | C8, day | $E$, V | $I_0$, mA |
| --- | --- | --- | --- | --- | --- |
| 140 | −0.628 | 4.9 | 133 | −0.828 | 0.68 |
| 225 | −0.638 | 1.7 | 216 | −0.810 | 0.24 |
| 308 | −0.635 | 2.3 | 322 | −0.810 | 0.13 |
| 400 | −0.635 | 5.3 | 397 | −0.802 | 0.13 |
| 532 | −0.660 | 3.5 | 525 | −0.805 | 0.10 |
| 652 | −0.553 | 5.0 | 666 | −0.808 | 0.11 |
| 751 | −0.578 | 3.3 | 749 | −0.808 | 0.10 |
| 877 | −0.587 | 6.5 | 889 | −0.799 | 0.09 |
| 1017 | −0.613 | 6.2 | 986 | −0.782 | 0.07 |
| 1136 | −0.417 | 2.1 | 1099 | −0.790 | 0.04 |
| 1262 | −0.560 | 2.4 | 1246 | −0.830 | 0.04 |
| 1380 | −0.553 | 2.1 | 1336 | −0.792 | 0.03 |
| 1484 | −0.500 | 2.2 | 1481 | −0.790 | 0.02 |
| 1618 | −0.337 | 1.7 | 1607 | −0.799 | 0.02 |
| 1717 | −0.556 | 1.0 | 1747 | −0.790 | 0.02 |
| 1856 | −0.450 | 0.8 | 1854 | −0.800 | 0.02 |
| 2107 | −0.531 | 0.6 | 2078 | −0.787 | 0.01 |
| 2235 | −0.530 | 0.4 | 2232 | −0.790 | 0.01 |
| 2396 | −0.545 | 0.5 | 2417 | −0.790 | 0.01 |
| 2669 | −0.328 | 0.4 | 2660 | −0.797 | 0.02 |

**Your work.** Take one pipe by hand, or both with a spreadsheet.

1. Show that 1 mA in one day takes 25.0 mg of iron, if each atom gives two electrons.
2. Take the first current as the current of all days before the first reading. Then add up strips: the mean of two neighbouring currents, times the days between them. The sum has the unit mA times day.
3. Turn the sum into grams. This is the mass that you predict.
4. Divide the mass by the area and by 7.87 g/cm³. How many micrometres is that in all, and in one year?
5. Look at the currents of F8 from the first year to the last. Which part of the loss came in the first three years?
6. Add 0.31 V to each $E$ and you have it against SHE. Find the lowest and the highest potential of each pipe. The soil had a pH of 7.9 to 8.5 at Berwick and of 5.4 to 6.0 at Sardis. Draw both pipes as boxes on a copy of @fig:pou-map-of-iron.
7. Write down, before you turn the page: which pipe does the map call the safer one?
:::

One number as a test of your spreadsheet: up to day 400 the pipe F8 should have 1,482 mA times day.

::: example ex:pou-pipe (One line of the report)
A pipe had a current of 2.8 mA for 140 days. How much iron is that?

*The charge.* $2.8\times10^{-3} \times 140 \times 86{,}400 = \qty{3.39e4}{C}$.

*The iron.* $\qty{3.39e4}{C} \times 55.85/(2 \times 96{,}485) = 9.8$ g.

*The short way.* $2.8 \times 140 \times 25.0 = 9800$ mg.
:::

Do your own work first. The rest of the page has the weighed masses and our results.

## Compare {#sec:pou-lab-compare}

The four pipes that stayed for seven years, with our sums and with the balance:

| Pipe | Site | Our sum, mA times day | Computed, g | Weighed, g |
| --- | --- | --- | --- | --- |
| F8 | Berwick Lock | 6710 | 168 | 125 |
| E8 | Bonnet Carre | 4140 | 104 | 71 |
| D8 | Grenada Dam | 2580 | 65 | 55 |
| C8 | Sardis Dam | 254 | 6.4 | 4.8 |

::: figure fig:pou-soils-of-the-report {fig=p7-12-soils-of-the-report width=1}
Computed against weighed for sixteen pipes, on two scales where each step is a factor of ten. On the line both agree. The band is a factor of 1.5 to each side. Data from [@schwerdtfeger1971].
:::

**The order is right.** The current puts the four soils in the same order as the balance, over a range of 26 times. Nobody had to dig to know that Sardis is the quiet place.

**The size is a little high.** Divide the computed mass by the weighed one for each of the sixteen pipes. The mean is 1.3. It is 1.4 at Berwick, 1.7 at Bonnet Carre, and 1.1 at the two others. One reason may lie in our number 2. If each iron atom gave three electrons, all computed masses would fall by a third. Another reason lies in the time between two readings. You drew a straight line through three months, and nobody saw them.

**The rate falls.** At F8 the current went from 4.9 mA to 0.4 mA. By day 1017 two thirds of the iron were gone. So never take the loss of the first year times fifty for a loss in fifty years. It would be far too much.

## Now the map {#sec:pou-lab-map}

::: figure fig:pou-pipes-on-the-map {fig=p7-12-pipes-on-the-map width=1}
The four pipes on the map of iron. Each box has the range of its potentials in seven years and the range of pH of the soil at its site. The number is the weighed loss. Data from [@schwerdtfeger1971], borders as in @fig:pou-map-of-iron.
:::

C8 lies wholly in the field "dissolves". F8 lies wholly in the fields of the solids. So, by the map, F8 has the better place. The balance says the opposite, with 125 g against 4.8 g.

Is the map wrong? It is not. C8 can dissolve, and it does. But the soil at Sardis was wet to the top, and the author read the low potential, about −0.8 V on the scale of the report, as a sign that little oxygen came. Without a taker nothing goes fast. F8 had oxygen. Its solid was stable, but it did not close the door.

So keep this pair in mind when somebody shows you a map and says "safe" or "bad". The box of C8 is in the bad field and hardly loses anything. The box of F8 is in the good field and has lost a third of a millimetre all round.

A map of iron, water and nothing else also leaves things out. Soil has carbon dioxide, sulfur and living things in it. We do not know from the report which solids lay on these pipes.

## Change one thing {#sec:pou-lab-change}

- Leave out every second reading of F8 and compute the mass again. By how much does it change? What does it say about the months between the visits?
- The data folder has the readings of E8 and D8, too. At D8 the potential jumped by 0.25 V in some months. Does the current jump with it?
- Compute the loss of F8 with three electrons for each atom. Is it nearer to the balance? Do the same for all four pipes. Can one rule serve them all?
