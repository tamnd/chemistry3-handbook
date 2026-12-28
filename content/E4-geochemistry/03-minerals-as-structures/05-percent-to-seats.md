---
title: From Percent to Seats
---

A laboratory sends you a list: so many percent of this oxide, so many of that one. The list adds up to a hundred. Is it olivine? Which one? And is the list any good? A pencil and the molar masses answer all three.

## Why oxides? {#sec:gst-why-oxides}

There is no \ce{MgO} in an olivine, and no \ce{SiO2}. There are ions in seats. All the same a rock analysis is written in percent of oxides by mass. The instrument counts the metals, and in most cases it does not measure the oxygen. Each metal is then written with the oxygen that belongs to its charge. If all goes well, the sum comes out near 100, and this is a first test of the measurement.

For iron one has to choose, because it can be 2+ or 3+. Many lists give all of it as \ce{FeO}. We do the same here and come back to it below.

## Four steps to the seats {#sec:gst-four-steps}

The oxygens of a mineral are its frame, and their number in the formula is known: 4 in an olivine, 8 in a feldspar, 12 in a garnet. So we count everything against oxygen.

1. *Percent to moles.* Divide the percent of each oxide by its molar mass (@def:mol-molar-mass). This is the number of moles in 100 g.
2. *Moles to oxygen.* Multiply with the number of oxygens in the oxide, and add them all up.
3. *The factor.* Divide the oxygens of the formula by this sum.
4. *Metals.* Multiply the moles of each oxide with the number of its metal ions and with the factor.

The molar masses are 60.08 g/mol for \ce{SiO2}, 101.96 for \ce{Al2O3}, 71.84 for \ce{FeO}, 40.30 for \ce{MgO}, 56.08 for \ce{CaO}, 61.98 for \ce{Na2O} and 94.20 for \ce{K2O}.

::: example ex:gst-olivine-formula (An olivine from a list)
A list says 40.9 percent \ce{SiO2}, 49.4 \ce{MgO} and 9.8 \ce{FeO}. We computed it from a formula and rounded it. Find the formula.

::: figure fig:gst-percent-to-seats {fig=e4-03-percent-to-seats width=1}
The five columns of the calculation. Moles are for 100 g of olivine. The last column is the column of the metal ions times the factor 1.4686.
:::

The oxygens add up to 2.7237 mol. The formula has 4, so the factor is $4/2.7237 = 1.4686$. The seats are 1.000 silicon, 1.800 magnesium and 0.200 iron. The formula is \ce{Mg_{1.8}Fe_{0.2}SiO4}, and
$$ \mathrm{Fo} = 100\times\frac{1.800}{1.800+0.200} = 90. $$

*Check.* An olivine has three seats for four oxygens, two large and one small. We found 1.000 + 1.800 + 0.200 = 3.000. The calculation did not know about the three. It came out.
:::

The check is the best part of the whole procedure. We forced the oxygens to be four, and nothing else. If the metals then fill three seats, one silicon and two others, the list and the structure agree.

::: example ex:gst-plagioclase (A plagioclase from a list)
58.7 percent \ce{SiO2}, 26.2 \ce{Al2O3}, 7.9 \ce{CaO} and 7.2 \ce{Na2O}.

The moles in 100 g are 0.9770, 0.2570, 0.1409 and 0.1162. The oxygens are 1.9541 + 0.7709 + 0.1409 + 0.1162 = 2.9820, and the factor is $8/2.9820 = 2.6828$. With two aluminiums in \ce{Al2O3} and two sodiums in \ce{Na2O} the seats are
$$ \text{Si } 2.62, \quad \text{Al } 1.38, \quad \text{Ca } 0.38, \quad \text{Na } 0.62, \quad \text{sum } 5.00. $$
The four tetrahedra are full (2.62 + 1.38 = 4.00), and so is the hole (0.38 + 0.62 = 1.00). The crystal is An38.

*Check.* Calcium and aluminium must change in step. There is 0.38 calcium, so aluminium has to be 1.38. It is.
:::

## What the sum says {#sec:gst-what-the-sum-says}

Now the same olivine with a slip. Somebody types 44.9 percent \ce{MgO} for 49.4. The total falls from 100.1 to 95.6, and the seats add up to 2.958. Where are the missing seats? Silicon brings two oxygens for each ion, and magnesium brings one. With too little magnesium the oxygens belong more to silicon, and so fewer metals come for each four of them.

::: figure fig:gst-sum {fig=e4-03-sum-of-the-seats width=1}
Seats for four oxygens in three lists of the same olivine. First the good list. Then a list in which \ce{SiO2} is one percent of its value too high, as an instrument may give it. Last the list with two digits swapped. The lists are invented. The axis begins at 2.90, and the line at 3 is what an olivine must have.
:::

An error of one part in a hundred in the silicon moves the sum from 3.000 to 2.995. So a sum between 2.99 and 3.01 is what a careful analysis can give, and 2.96 is not. The two tests see different things:

- The *total* of the percents finds what is missing from the list altogether: an oxide that nobody looked for, water, or a surface that was not flat.
- The *sum of the seats* finds wrong proportions. If all numbers are too low by the same three percent, the seats do not notice it, because only ratios go into them.

A good total says little. Two minerals that were measured together, half on this grain and half on that one, give a total of 100 as well. Their seats give them away, and you will meet such a list in @lab:gst-formula-of-a-crystal.

Three things are outside the reach of both tests. Iron and magnesium in olivine have the same charge, so a mistake that takes from one what it gives to the other in moles leaves the seats at three. If some iron is 3+, a list with all iron as \ce{FeO} counts too little oxygen, and the sum comes out a little above three. For minerals like garnet this is even used the other way round, to estimate how much of the iron is 3+. And no sum says which atom sits in which seat. We put aluminium into the tetrahedra first because the structure is known.

::: figure fig:gst-which-analysis {fig=e4-03-check-which-analysis width=1}
Four invented lists for @chk:gst-which-analysis, two called olivine and two called plagioclase. The last two columns are the total of the percents and the sum of the seats, for 4 or for 8 oxygens.
:::

::: check chk:gst-which-analysis
1. Which lists in @fig:gst-which-analysis have a sum of the seats that fits their name?
2. Which list has a poor total and may still be used for a formula? Why?
3. One list has two of its numbers swapped. Which list is it, and which two numbers?
4. A list of an olivine has a total of 100.0 and a sum of 3.001. Somebody says: "So it must be right." Which mistake could still be in it?
:::
