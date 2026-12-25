---
title: What the method needs
---

Three reactions, and three good answers. It would be wrong to think that the method always works so well. We chose small molecules, thin gases and heavy bonds. Here is what goes wrong with others, and how you see it before you trust a number.

## The floor stands in the exponent {#sec:keq-exponent}

A sum that is 5 % wrong makes $K$ wrong by some 5 %. A floor that is 5 % wrong can make it useless.

::: figure fig:keq-exponent {fig=p6-07-error-in-the-exponent width=1}
What an error in $\Delta E_0$ does to $K$: the factor for 1, 2 and 5 kJ/mol against the temperature.
:::

@fig:keq-exponent has the factor $\mathrm{e}^{\delta E/(RT)}$ for an error $\delta E$ of the floor. At 298 K 1 kJ/mol changes $K$ by the factor 1.5, and 5 kJ/mol by 7.5. In the heat it is milder: at 1000 K 5 kJ/mol give 1.8. *So the first question to a computed constant is always: how well is the floor known?* For HD it was known to some ten joules. For a molecule of ten atoms it may be some kilojoules, and then nobody should print two digits of a constant at room temperature.

Quantum chemistry can compute floors, too. Q2 tells how, and how far you can trust them. What you have learned here stays the same: the sums turn a floor into a constant.

## Loose parts {#sec:keq-loose-parts}

The two $\ce{CH3}$ groups of ethane can turn against each other. There are three equal wells and three humps between them, each 12.2 kJ/mol high [@cccbdbrotation2022]. What kind of motion is this? In the cold it is a slow shaking in one well. In great heat it is a free turn. At room temperature it is neither.

::: figure fig:keq-loose {fig=p6-07-loose-parts width=1 interactive=loose-parts}
Left: ethane, seen along its middle bond. Right: the sum for the turn of the two groups against each other. Line: from the levels between the humps, computed by us. Broken lines: a spring, and a free turn. In the moving figure you turn the front group and choose the temperature.
:::

@fig:keq-loose has the sum from the true levels, and beside it the two simple formulas. The spring gives 1.33 at 298 K, the free turn 2.68, and the levels give 1.38. Here the spring is good enough. At 1000 K it is 11 % too low. Long chains have many loose bonds, and then errors of 10 % multiply. When a program treats each motion as a spring, look at its lowest frequencies first.

## Molecules that feel each other {#sec:keq-feel}

All sums of this chapter are for *one* molecule by itself. In a gas at 1 bar this is good. In a liquid each molecule touches ten others, and no ladder is only its own. Then you must count the states of the whole crowd. That is a harder count, and Chapters 10 and 11 begin with it. For a reaction in water the ladders of the gas give only the first half of the answer.

::: figure fig:keq-needs {fig=p6-07-what-the-method-needs width=1}
Four questions before you trust a computed constant. For each: how you ask it, and what a bad answer costs.
:::

::: pitfall pit:keq-no-clock (A constant has no clock)
A computed constant says where a reaction would stop. It says nothing about the way there. Cold liquid hydrogen "should" be nearly all para, and it takes weeks to get there (@sec:oph-bottle). A mixture may never get there. A large $K$ also says nothing about safety. How fast a reaction goes is a question for Chapter 14.
:::

## From light to the tables {#sec:keq-tables}

You may think that heats and entropies are measured and that spectra explain them. For small gases it is mostly the other way round.

::: figure fig:keq-to-table {fig=p6-07-from-spectrum-to-table width=1}
How a number for a small gas gets into a table: the spectrum gives the ladder, the sum gives the entropy and the heats, and one heat of a reaction gives the floor.
:::

The entropy of $\ce{HI}$ in a table was *computed* from its ladder, as in @sec:stp-table-or-test. So if you compute $K$ from our sums and then "test" it with $\Delta G^\circ$ from the same table, you compare a number with itself. @exr:keq-is-it-a-test shows how well this goes. A test needs a vessel: Bodenstein's bulbs, or the quartz of 1910.

What is this good for? A spectrum taken at one temperature is enough. The sums then give $K$ at *each* temperature, also at those where no vessel stays whole. Air in the greatest heat and the gas of a star are two such cases, and the problems have both.

And once more look at the points of HD. The constant is 4 in the heat and falls in the cold, in a way that you can compute. So the share of $\ce{HD}$ in a gas is a *thermometer*. It works also when the gas is long gone from its hot place, if its partners were frozen in. Other pairs of light and heavy atoms do the same, with much smaller steps. E10 reads the warmth of old seas with it.
