---
title: The Charges Must Balance
---

## A check without an instrument {#sec:rvr-no-instrument}

Somebody hands you a sheet of paper. On it is the analysis of a water, eight ions in milligrams per litre. The laboratory is far away and the bottle was thrown out long ago. Can you find out if the numbers are right?

To a good part you can, and you need nothing but the sheet. You have done it once in P2 with a river and with the sea (@lab:sol-charge-balance). Here the **charge balance** gets the rank of a law, because from now on you will use it for more than a check.

::: law law:rvr-charge-balance (The balance of the charges) {evidence=lab:rvr-four-rivers lean="none: a law of nature, the electric neutrality of a piece of matter"}
In each water, the charges of all plus ions together are equal to the charges of all minus ions together:
$$ 2[\ce{Ca^2+}] + 2[\ce{Mg^2+}] + [\ce{Na+}] + [\ce{K+}] + [\ce{H+}] + \dots = [\ce{HCO3-}] + 2[\ce{SO4^2-}] + [\ce{Cl-}] + [\ce{NO3-}] + \dots $$ {#eq:rvr-charge}
:::

How strictly does nature keep it? Suppose that in a litre of river water one plus charge in a million had lost its partner. That is a few nanomoles of charge, which sounds like nothing. But a cloud of free charge of this size, held in a ball of one litre, would have a voltage of tens of millions of volts at its edge. A lightning flash would end it long before. So a gap in a table is never in the water. It is always in the *table*.

::: example ex:rvr-mississippi (The Mississippi, row by row)
Do the numbers of the opening close? A litre has 38 mg of calcium, 10 mg of magnesium, 20 mg of sodium and 2.9 mg of potassium. On the other side stand 113 mg of hydrogencarbonate, 51 mg of sulfate, 24 mg of chloride, 0.3 mg of fluoride and 2.4 mg of nitrate [@hem1985].

A guess first. The minus ions weigh 191 mg and the plus ions only 71 mg. Does that speak against the balance?

The sum. Divide each mass by the molar mass, and multiply it by the charge (@fig:rvr-count-the-charges). The plus side is $1.90 + 0.82 + 0.87 + 0.07 = 3.66$ mmol. The minus side is $1.85 + 1.06 + 0.68 + 0.02 + 0.04 = 3.65$ mmol. The gap is 0.02 of 7.31, which is 0.2 percent.

*What this means:* the masses do not balance, and they need not. The charges do. For a water with this much in it a gap of 1 or 2 percent is good work [@hem1985], so nothing large is missing on this sheet.
:::

::: figure fig:rvr-count-the-charges {fig=e2-07-count-the-charges width=1}
The Mississippi, row by row, from milligrams to millimoles of charge. The analysis is measured [@hem1985]. The last column and the sums are calculated.
:::

## The hole in the Amazon {#sec:rvr-amazon-gap}

::: example ex:rvr-amazon (Which ion did they leave out?)
The litre from Óbidos has 4.3 mg of calcium, 1.1 mg of magnesium and 1.8 mg of sodium. It has 19 mg of hydrogencarbonate, 3.0 mg of sulfate, 1.9 mg of chloride, 0.2 mg of fluoride and 0.1 mg of nitrate. In the place of potassium the table has a dash [@hem1985]. How much potassium could there be?

A guess first: will the plus side or the minus side be too small?

The sum. Plus: $0.215 + 0.091 + 0.078 = 0.384$ mmol. Minus: $0.311 + 0.062 + 0.054 + 0.011 + 0.002 = 0.440$ mmol. The gap is 0.056 of 0.824, or 6.8 percent, and the plus side lacks it. If all of it is potassium, a litre held $0.056 \times 39.1 = 2.2$ mg.

*What this means:* the law gives you a number for an ion that nobody has measured. It is an upper limit and no measurement. Each fault of all the other rows sits in it, too. There is a second witness: an older report has another bottle from Óbidos, with 1.8 mg/L of potassium [@livingstone1963].
:::

::: figure fig:rvr-missing-ion {fig=e2-07-find-the-missing-ion width=1}
Two waters with a gap. Left, the Amazon at Óbidos lacks plus charges, and the table has no potassium [@hem1985]. Right, Mud Pond in Maine, the mean of 1983 to 1987, lacks plus charges even though all four metals were measured [@epaltm2025]. Here the pH tells what is missing.
:::

## The ion that was not a metal {#sec:rvr-mud-pond}

The gap of the Amazon is a forgotten row. The next one is a discovery. In Hancock County in Maine two small ponds lie 400 m from each other, on hard old rock. For more than forty years people have taken water out of both, and we have added up their samples of the years 1983 to 1987 [@epaltm2025]. The amounts are small, so we count in micromoles of charge in a litre.

| | Mud Pond | Salmon Pond |
| --- | ---: | ---: |
| calcium | 30 | 68 |
| magnesium | 27 | 31 |
| sodium | 99 | 86 |
| potassium | 7 | 8 |
| *plus, all four* | *163* | *193* |
| sulfate | 100 | 52 |
| chloride | 89 | 73 |
| nitrate | 0 | 0 |
| *minus, all three* | *188* | *125* |
| pH | 4.70 | 6.83 |

First Salmon Pond. The minus side lacks 68. But we have not put in the hydrogencarbonate, and it was not on our list. So the gap *is* the hydrogencarbonate, or most of it. You have found the most important ion of a lake by taking away the others.

Now Mud Pond. Here the *plus* side lacks 25. All common metals are on the list. Which plus ion could hide there? Look at the last row. A pH of 4.70 means 20 µmol of hydrogen ions in a litre. There it is. The missing ion is no metal but the acid itself. What still lacks is aluminium: the water of this pond held 363 µg of it in a litre, and acid water leaches it out of clay [@epaacidrain2026].

So the same sum, plus metals less strong minus ions, tells two stories. If it is above zero, a water has hydrogencarbonate, and there is something that can catch an acid. If it is below zero, the acid has won. Hydrology has a name for this difference, the *acid neutralizing capacity*. In this chapter we call it the *buffer* of the water.

::: definition def:rvr-buffer-of-a-water (The buffer of a water) {lean="none: a definition"}
The *buffer of a water* is the amount of strong acid that a litre can take up until its hydrogencarbonate is used up. In a water with little else in it, it is the charge of $\ce{Ca^2+}$, $\ce{Mg^2+}$, $\ce{Na+}$ and $\ce{K+}$ less the charge of $\ce{SO4^2-}$, $\ce{Cl-}$ and $\ce{NO3-}$.
:::

E6 gives it its full name, alkalinity, and all its equations. For us the short form will do, and it does well: titrated in the laboratory, the buffer was 51 µmol/L in Salmon Pond and −25 µmol/L in Mud Pond.

## When a balance lies {#sec:rvr-balance-lies}

A balance that closes is a good sign, but it can fool you in three ways.

*It was made to close.* Before about 1960 many laboratories did not measure sodium, for this was hard. They wrote down as much sodium as closed the gap [@hem1985]. Such a sheet always passes.

*Two faults can cancel.* If calcium is too low by 0.5 mmol and hydrogencarbonate as well, the sums agree and both rows are wrong.

*Some things have no charge.* Dissolved silica, sugar, a pesticide or a solvent leave no gap. The law is blind to them. A water with a perfect balance can hold a thing that you would not want to drink.

And if there is a gap, the law tells you that something is wrong. It does not tell you *what*. For that you need a second witness, as the pH was for Mud Pond.

::: check chk:rvr-charges
A bottle has on its label, in milligrams per litre: calcium 80, magnesium 24, sodium 23, hydrogencarbonate 305, chloride 35.5. The numbers are invented and come out smoothly.

1. Turn each into millimoles of charge.
2. The label forgot one ion. Is it a plus ion or a minus ion, and how many millimoles of charge does it have?
3. Suppose that it is sulfate. How many milligrams are in a litre?
:::
