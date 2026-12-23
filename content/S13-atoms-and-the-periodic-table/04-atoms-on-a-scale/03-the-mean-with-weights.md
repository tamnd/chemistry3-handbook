---
title: The mean with weights
---

Let us solve the riddle of the wall. You now know the atoms of chlorine from their two peaks: 34.97 u and 36.97 u, with 76 and 24 atoms in a hundred. What is the mean mass of an atom?

@fig:iso-three-views-chlorine-gas shows where the question comes from. In a tube of chlorine gas the two sorts of atoms are mixed, and no eye can see it. Chlorine is poisonous, so the tube stays closed.

::: figure fig:iso-three-views-chlorine-gas {fig=s13-04-three-views-chlorine-gas width=1}
Chlorine in three views. Of the sixteen atoms in the middle, four are heavy.
:::

## One hundred atoms, added up {#sec:iso-one-hundred}

A mean is the sum of all, divided by how many there are. So take one hundred atoms, as in @fig:iso-hundred-atoms, and add up their masses.

::: figure fig:iso-hundred-atoms {fig=s13-04-hundred-atoms width=1}
One hundred atoms of chlorine, sorted into two heaps and added up. All masses are in u.
:::

The 76 light atoms have 2657.7 u together. The 24 heavy ones have 887.3 u. The sum is 3545.0 u for a hundred atoms, and so 35.45 u for one.

There it is, the number on the wall. It is the mass of an atom *in the mean*.

Many people compute something else. They take the two masses, 34.97 and 36.97, add them and divide by 2. This gives 35.97. It would be right if both isotopes had the same share. But there are three times as many light atoms, and each one has a vote. @fig:iso-plain-or-weighted shows the two results on one line.

::: figure fig:iso-plain-or-weighted {fig=s13-04-plain-or-weighted width=1}
Two means of the same two masses. Only the one with weights agrees with the wall.
:::

A mean in which each value counts with its share is a *weighted mean*. We state it once in words and once as a formula.

::: law law:iso-weighted-mean (The mean mass of the atoms of an element) {evidence=lab:iso-beans}
Multiply the mass of each isotope by its share, and add up all the products. The sum is the mean mass of an atom.

As a formula, with the masses $m_1$, $m_2$ and so on, and the shares $x_1$, $x_2$ and so on, written as decimal numbers:
$$ \overline{m} = x_1 m_1 + x_2 m_2 + x_3 m_3 + \dots $$ {#eq:iso-weighted-mean}
The shares add up to 1.
:::

::: lean law:iso-weighted-mean
**A computer checked this.** Lean checked that this mean always lies between the lightest and the heaviest isotope. It did so for any number of isotopes, when each of them has some share and their masses are not all equal.
:::

The line over the $m$ says "mean". A share of 75.80 percent is written as 0.7580 here.

::: example ex:iso-chlorine (The number on the wall for chlorine)
Chlorine has two isotopes: 34.969 u with 75.80 percent and 36.966 u with 24.20 percent. By @eq:iso-weighted-mean
$$ \overline{m} = \qty{0.7580}{} \times \qty{34.969}{u} + \qty{0.2420}{} \times \qty{36.966}{u} = \qty{26.507}{u} + \qty{8.946}{u} = \qty{35.45}{u}. $$

*Does it fit?* The mean must lie between 34.97 and 36.97, and nearer to the isotope with the larger share. Both are true.
:::

::: example ex:iso-neon (Three isotopes)
Neon has 19.992 u with 90.48 percent, 20.994 u with 0.27 percent and 21.991 u with 9.25 percent. Now there are three products:
$$ \overline{m} = \qty{0.9048}{} \times \qty{19.992}{u} + \qty{0.0027}{} \times \qty{20.994}{u} + \qty{0.0925}{} \times \qty{21.991}{u} = \qty{20.18}{u}. $$
The wall says 20.180. The middle isotope adds only 0.057 u. If you forget it, the shares no longer add up to 1.
:::

## Where the bar stands level {#sec:iso-seesaw}

You can also see the mean without a sum. In @fig:iso-seesaw-of-chlorine a light bar carries a scale of masses. The 76 light atoms lie at 34.97 and the 24 heavy ones at 36.97. Where must the foot stand, so that the bar is level?

::: figure fig:iso-seesaw-of-chlorine {fig=s13-04-seesaw-of-chlorine width=1}
Two heaps on a bar. Each small square is one atom. The bar is level when the foot stands at the mean.
:::

It is like two children on a seesaw. The one with less mass sits farther out. Here the foot stands 0.48 u from the large heap and 1.52 u from the small one. The small heap has the longer arm. On this bar each atom counts as one, light or heavy. Its mass is its place on the scale, and not its pull.

So you can put the mean on the line before you compute. It lies *between* the isotopes, and it lies *nearer to the heap with more atoms*. In @fig:iso-weights-on-a-bar the shares change, and the foot goes with them.

::: figure fig:iso-weights-on-a-bar {fig=s13-04-weights-on-a-bar width=1 interactive=weights-on-a-bar}
Three mixtures of the same two isotopes. Ten, fifty and ninety of a hundred atoms are heavy.
:::

@fig:iso-mean-between-ends shows six elements from nature. Look for the flag in each row. It never stands outside, and it stands nearer to the larger disc.

::: figure fig:iso-mean-between-ends {fig=s13-04-mean-between-ends width=1}
The isotopes of six elements. A larger disc means a larger share, and the flag is the mean.
:::

## What the wall says, in one word {#sec:iso-relative-atomic-mass}

::: definition def:iso-relative-atomic-mass (Relative atomic mass) {lean="none: a name for a mean that is divided by a unit"}
The **relative atomic mass** of an element is the mean mass of its atoms, divided by 1 u. It is a number without a unit.
:::

For chlorine the mean mass is 35.45 u, and the relative atomic mass is 35.45. The word "relative" means "compared with": the number says how many times the mean atom is as heavy as one twelfth of a carbon-12 atom. The table on the wall prints this number, so you will not find a unit there.

::: misconception mis:iso-each-atom (The number on the wall is the mass of each atom)
*"One atom of chlorine has the mass 35.45 u."* No atom has it, as @fig:iso-misconception-each-atom shows. The number belongs to a crowd. Suppose that the families in your street have 1.6 children in the mean. You will not meet six tenths of a child.

But for a crowd the number is right, as @sec:iso-one-hundred has shown. A pinch of table salt has so many chlorine atoms that their masses add up as if each one had 35.45 u.
:::

::: figure fig:iso-misconception-each-atom {fig=s13-04-misconception-each-atom width=1}
Twenty atoms of chlorine, once wrong and once right. With 5 heavy atoms among 20 the mean is 35.47, close to 35.45.
:::

Bromine sets a trap here. The wall says 79.90. That is nearly 80, so it looks like the mass of bromine-80. @fig:iso-bromine-trap shows what is there: no bromine-80 at all, and nearly equal shares of 79 and 81.

::: figure fig:iso-bromine-trap {fig=s13-04-bromine-trap width=1}
The mass spectrum of bromine, for single atoms. The mean falls into the gap.
:::

::: pitfall pit:iso-share-of-atoms (Share of what?)
The share of an isotope counts atoms. It is no share of the mass. In 100 g of chlorine there are not 75.8 g of chlorine-35, but 74.8 g. The heavy atoms bring a little more mass than their number says. The difference is small for chlorine and large for hydrogen, where one isotope has twice the mass of the other.
:::

::: check chk:the-mean-with-weights
1. Go back to your prediction for the bag with 75 beans of 35 mg and 25 beans of 37 mg. Compute the mean.
2. Where on the bar does the foot stand if both isotopes have the same share?
3. An element has two isotopes with 10.0 u and 11.0 u, and its mean mass is 10.8 u. Which isotope has the larger share? Say it without a computation.
:::
