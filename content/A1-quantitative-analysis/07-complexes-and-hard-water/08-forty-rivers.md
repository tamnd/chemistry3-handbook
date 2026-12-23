---
title: Forty Rivers
---

## The question {#sec:edt-rivers-question}

In 1963 the Geological Survey of the United States printed a book of tables: what is dissolved in the rivers and lakes of the world [@livingstone1963]. Its author collected the numbers from many older papers. The Rhine at Basel is there with a bottle from 1837. *How hard is the water of the great rivers, and can you believe the rows?*

You need a pencil, a calculator and an hour. No substance is touched. The full set has forty rows, and eleven of them are here.

Write your guess first. The hardest of these rivers has about ______ times as much hardness as the softest.

::: lab lab:edt-forty-rivers (Forty rivers) {kind=data data=rivers-1963}

All numbers are in mg/L. An empty place means that the table has no number.

| River | $\ce{HCO3-}$ | $\ce{SO4^2-}$ | $\ce{Cl-}$ | $\ce{NO3-}$ | $\ce{Ca^2+}$ | $\ce{Mg^2+}$ | $\ce{Na+}$ | $\ce{K+}$ |
| --- | --: | --: | --: | --: | --: | --: | --: | --: |
| Derwent, Tasmania | 8.1 | 4.7 | 5 | 0 | 3 | 1.7 | 3 for both | |
| Amazon, Óbidos | 17.9 | 0.8 | 2.6 | | 5.4 | 0.5 | 1.6 | 1.8 |
| Nile, below Cairo | 85.8 | 4.7 | 3.4 | | 15.8 | 8.8 | 15.6 | 3.9 |
| Oder, Wrocław | 32.8 | 21.6 | 5 | | 25.7 | 3 | 5.9 | 4.9 |
| Bengo, Angola | 152 | 24 | 20 | 0 | 26 | 13 | 28 | |
| Danube, above Vienna | 167 | 14.7 | 2.4 | 2.1 | 43.9 | 9.9 | 2.8 | 1.6 |
| Rhine, Basel | 176 | 13.2 | 0.95 | | 55.7 | 4.8 | 1.2 for both | |
| Volga, Volsk | 210.4 | 112.3 | 19.9 | | 80.4 | 22.3 | 12.5 for both | |
| Colorado, Grand Canyon | 235 | 231 | 70 | 1.9 | 91 | 28 | 80 | 5.8 |
| Jordan, Jericho | 237.9 | 174.5 | 473.5 | | 80 | 71.4 | 253.4 | 14.9 |
| Pecos, Guadalupe | 102 | 733 | 59 | 0.7 | 266 | 39 | 48 | 3.2 |

1. *Count.* Divide calcium by 40.08 and magnesium by 24.31. The sum is the hardness in mmol/L. Do it for all eleven.
2. *Translate.* Multiply by 100.09 for mg/L of calcium carbonate, and by 5.61 for German degrees. Which rivers would the villagers call soft?
3. *Look for the odd one.* Is there a row with more magnesium than calcium, counted in mmol?
4. *Test the row.* Water has no charge. Add up the plus charges and the minus charges in mmol/L (@eq:cpx-charge gives the idea, and here each ion counts as often as it has charges). Do this for the Danube, the Oder and the Bengo. How large is the gap, as a part of both sums together? For the molar masses take 61.02, 96.06, 35.45 and 62.00 for the four on the left, and 22.99 and 39.10 for sodium and potassium.
5. *Decide.* Which of your three rows do you believe, and why?

:::

## Compare {#sec:edt-rivers-compare}

| River | Hardness, mmol/L | mg/L as $\ce{CaCO3}$ | German degrees | Mg, share of the hardness | Gap |
| --- | --: | --: | --: | --: | --: |
| Derwent | 0.14 | 14 | 0.8 | 0.48 | +6 % |
| Amazon | 0.16 | 16 | 0.9 | 0.13 | +5 % |
| Nile | 0.76 | 76 | 4.2 | 0.48 | +18 % |
| Oder | 0.76 | 77 | 4.3 | 0.16 | +26 % |
| Bengo | 1.18 | 118 | 6.6 | 0.45 | +0.4 % |
| Danube | 1.50 | 150 | 8.4 | 0.27 | +0.4 % |
| Rhine | 1.59 | 159 | 8.9 | 0.12 | +0.6 % |
| Volga | 2.92 | 293 | 16.4 | 0.31 | +0.3 % |
| Colorado | 3.42 | 343 | 19.2 | 0.34 | −0.9 % |
| Jordan | 4.93 | 494 | 27.7 | 0.60 | +0.9 % |
| Pecos | 8.24 | 825 | 46.2 | 0.19 | +0.1 % |

**The span.** From the Derwent to the Pecos the factor is 57. The rock decides. In the Pecos four fifths of the minus charges are sulfate, and calcium with so much sulfate points to gypsum in the ground.

**The odd one.** Only in the Jordan is there more magnesium than calcium. A test strip that sees only calcium would miss 60 percent of its hardness.

@fig:edt-rivers has all forty rivers. If calcium were all of the hardness, the points would lie on the line. The distance from the line is magnesium.

::: figure fig:edt-rivers {fig=a1-07-data-lab-rivers width=1}
The hardness of forty rivers against their calcium, on axes in powers of ten. The line is the hardness that calcium gives without magnesium. Data: [@livingstone1963].
:::

**The gaps.** For the Danube you find 3.17 mmol/L of plus charges and 3.14 of minus charges. The gap is 0.4 percent. For the Oder it is 1.91 against 1.13, and this is 26 percent. Something with a minus charge is missing, or a number is wrong, and the row does not say which. The printed hardness may still be right, but you cannot lean on it.

**The trap.** And the Bengo? You find 3.58 against 3.55, and this row closes as well as the Danube. But read the small print. At the head of the table with the rivers of Angola the report writes that this good agreement *suggests* a sodium that was computed and not measured [@livingstone1963]. The report suspects it, and it cannot prove it. A row that has been closed by hand closes well, whatever the other numbers are. The report says it on its page G8 in another way: two errors that cancel each other cannot be seen in the balance.

So a gap can tell you that a row is bad. No gap does not tell you that it is good. Of the forty rows, 22 close to 1 percent, and 7 have a gap of more than 5 percent.

@fig:edt-triangle puts the same rivers in a triangle that geologists use. Each corner is a water with only one kind of plus charge. In about half of these rivers calcium has more than half of the plus charges, and they lie in the part of the calcium corner. The Jordan and the La Plata have moved to the side of sodium.

::: figure fig:edt-triangle {fig=a1-07-labels-in-triangle width=1}
The plus charges of forty rivers, in percent. To read a point, follow the thin lines of each colour to its own side. Data: [@livingstone1963].
:::

**What the numbers cannot say.** They are one bottle or one year, from papers that go back to 1837. No row says what is in the river today. And the forty were chosen by us, large ones and a few small ones, so their mean is not the mean river of the world.

## Change one thing {#sec:edt-rivers-change}

Take a bottle of mineral water from a shop. The label has the same ions as the table. Compute its hardness and its gap. Between which two rivers does it stand? If the gap is large, look for an ion that you have forgotten. On many labels hydrogencarbonate stands apart from the others, or under another name.
