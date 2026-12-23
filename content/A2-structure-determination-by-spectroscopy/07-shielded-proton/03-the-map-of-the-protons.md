---
title: The Map of the Protons
---

## A map with fuzzy borders {#sec:shi-map}

You know why signals move. To use it, you need the places. @tbl:shi-ruler is made from many measured molecules [@wikipediahnmr2026]. Read it like this: a $\ce{CH2}$ with a chain on one side and an OH on the other side stands near 3.5 ppm.

| The group beside it | $\ce{CH3}$ | $\ce{CH2}$ | $\ce{CH}$ |
| --- | --- | --- | --- |
| a chain | 0.8 | 1.3 | 1.6 |
| a C=C | 1.6 | 2.0 | 2.6 |
| the C=O of a ketone | 2.1 | 2.2 | 2.6 |
| a ring of benzene | 2.3 | 2.6 | 2.9 |
| a bromine atom | 2.7 | 3.4 | 4.1 |
| a chlorine atom | 3.0 | 3.4 | 4.0 |
| the O of an alcohol | 3.3 | 3.5 | 3.8 |
| the O of an ester | 3.6 | 4.1 | 5.0 |

Table: The ruler of the protons: shift in ppm of a hydrogen on the carbon atom beside the group. A real value can differ by 0.2 ppm, and sometimes by more. {#tbl:shi-ruler}

Do not learn it by heart. Look for the order in it.

- *Down the table* the neighbour pulls more. A chain does little, and oxygen does much.
- *Across the table*, from $\ce{CH3}$ to $\ce{CH}$, each hydrogen that is replaced by carbon adds 0.1 to 0.9 ppm. Carbon pulls a little harder than hydrogen does.
- *The oxygen of an ester* pulls harder than the one of an alcohol. The C=O next to it pulls at the same oxygen atom, so this oxygen takes more from the other side.

Some hydrogens do not sit beside a group. They are a part of it. In the records that this volume uses, hydrogens on a C=C stand between about 4.8 and 7.7 ppm, and those on a ring of benzene between about 6.4 and 8.1. The hydrogen of an aldehyde is near 9.5 on a chain and near 10 on a ring. And the hydrogens on oxygen and nitrogen have no fixed place at all. They can stand almost anywhere, and Chapter 9 makes a case of them.

::: figure fig:shi-map-of-protons {fig=a2-07-map-of-protons width=1}
The sheet as a map. Each bar is the land of one group, and the borders are not sharp. The arrow says which way a signal goes when a neighbour pulls electrons away. The land of the rings lies far to the left, and electronegativity does not explain it. @sec:shi-round-the-ring does.
:::

The map also strikes things out. No signal between 9 and 10.5 ppm? Then an aldehyde has a hard time on the list. Nothing between 6 and 9? Then a benzene ring with hydrogens is excluded. An *empty* land is a strong clue, often stronger than a full one, because a signal at 3.5 has many explanations.

## Two neighbours {#sec:shi-two-neighbours}

What if a $\ce{CH2}$ has a pulling group on *both* sides? The simplest thing is to let both pull and to add. Take the step that each group makes from the value on a chain, 1.3 ppm, and add both steps:
$$ \delta(\ce{X-CH2-Y}) \approx \qty{1.3}{} + (\delta_\mathrm{X} - \qty{1.3}{}) + (\delta_\mathrm{Y} - \qty{1.3}{}) . $$ {#eq:shi-two-steps}
Here $\delta_\mathrm{X}$ and $\delta_\mathrm{Y}$ are the numbers of the column $\ce{CH2}$ in @tbl:shi-ruler. This rule is no law of nature. It is a guess that has to pass a test.

::: example ex:shi-place-it (Four guesses and four measurements)
In each of these molecules one $\ce{CH2}$ stands between two groups. Guess first, then look at the record of the BMRB [@bmrb2026].

*Linoleic acid.* The $\ce{CH2}$ between two C=C: $1.3 + 0.7 + 0.7 = 2.7$. Measured: 2.77.

*3-Phenylprop-2-en-1-ol* (cinnamyl alcohol), $\ce{C6H5-CH=CH-CH2-OH}$. Between a C=C and an OH: $1.3 + 0.7 + 2.2 = 4.2$. Measured: 4.25.

*4-(Hydroxymethyl)phenol* (4-hydroxybenzyl alcohol), $\ce{HO-C6H4-CH2-OH}$. Between a ring and an OH: $1.3 + 1.3 + 2.2 = 4.8$. Measured: 4.62.

*Ethyl 3-oxobutanoate*, $\ce{CH3-CO-CH2-CO-O-C2H5}$. Between two C=O, one of a ketone and one of an ester: $1.3 + 0.9 + 0.9 = 3.1$. The table has no line for the C=O of an ester, so we took 2.2 for both. Measured: 3.46.

Three guesses are within 0.2 ppm, and the last one is 0.4 too low. That is what you can expect: *within half a ppm*. It is good enough to tell a $\ce{CH2}$ at 2.8 from one at 4.2. It is not good enough to choose between 3.4 and 3.6.
:::

How far can you push the rule? Take a carbon atom and put chlorine on it, one atom after the other. The shifts are 0.22 for $\ce{CH4}$, 3.0 for $\ce{CH3Cl}$, 5.30 for $\ce{CH2Cl2}$ and 7.26 for $\ce{CHCl3}$ [@fulmer2010; @wikipediahnmr2026]. The steps are 2.8, 2.3 and 2.0.

::: figure fig:shi-two-neighbours-add {fig=a2-07-two-neighbours-add width=1}
One, two, three chlorine atoms. The dashed line adds the first step again and again. The measured points stay below it, and each new atom moves the signal a little less than the one before.
:::

Each new chlorine atom moves the signal, but the third one moves it less than the first. The carbon atom has already given away much of what it had, and the chlorine atoms now pull against each other. So @eq:shi-two-steps is for two neighbours, and with three it guesses too high.

::: check chk:shi-place
@fig:shi-check-place shows an ester with letters at its hydrogens. It is no molecule of a record here, so you have only the table.

1. Give each letter a place in ppm.
2. Which two letters could you mix up, if you had only the shifts?
3. The signals have areas, too. What would help you with question 2?
:::

::: figure fig:shi-check-place {fig=a2-07-check-place width=1}
An ester with five kinds of hydrogen. Where does each one stand on the sheet?
:::
