---
title: The mole
---

We have a row of heaps: 1.008 g of hydrogen, 12.011 g of carbon, 15.999 g of oxygen, 55.845 g of iron. Each has the same number of atoms. How many is that?

Do what you did with the bag. Divide the mass of the heap by the mass of one. For carbon the heap is 12.011 g, and one atom is 12.011 u on the average. So we need one more fact: how heavy is 1 u in grams? It has been measured. One u is $\const[4]{m_u}$, and a kilogram has 1000 g, so

$$ \qty{1}{u} = 1.661\times10^{-24}\ \unit{g}. $$

The number is hard to picture, and you need not try. Written out, it has 23 zeros behind the point before the first other digit. Take it for now as you take the mass on a packet of flour. In the last section of this chapter you measure the same thing yourself, with a battery and a syringe.

::: derivation der:mol-gram-bridge (Why the digits agree) {lean="none: one quotient, in which the same factor cancels"}
Let one atom have the mass $a \times \qty{1}{u}$. For carbon, $a$ is 12.011. Take a heap of the same digits in grams, $a \times \qty{1}{g}$. The number of atoms in the heap is
$$ N = \frac{a \times \qty{1}{g}}{a \times \qty{1}{u}} = \frac{\qty{1}{g}}{\qty{1}{u}} = \frac{1}{1.660\,54\times10^{-24}} = 6.022\times10^{23}. $$ {#eq:mol-gram-bridge}
The factor $a$ cancels. So the number does not depend on the atom.
:::

This is the number of the row: 602,200,000,000,000,000,000,000. It is not a secret of nature. It says how many times 1 u goes into 1 g, as 1000 says how many times a gram goes into a kilogram. If chemists had weighed in ounces, their number would be another one, and the atoms would be the same.

Look at it on a ruler in @fig:mol-gram-bridge. Each step to the right makes the mass ten times larger. The arrow is the factor of @eq:mol-gram-bridge. It has one length, for the light atom and for the heavy one. It starts among masses that nobody can feel, and ends where a kitchen scale works.

::: figure fig:mol-gram-bridge {fig=p1-02-gram-bridge width=1 interactive=gram-bridge}
From one atom to a heap that you can weigh. The upper ruler is in u, the lower one in g. The dashed lines are 1 u and 1 g. In the shaded part, from 0.0001 g, a laboratory balance can feel the mass.
:::

## A word for the number

A baker does not say "twelve eggs, twelve rolls, twelve candles". She says a dozen of each. A chemist has a word of the same kind for a much larger number.

::: definition def:mol-mole (The mole) {lean="none: a definition, with nothing to prove"}
One **mole** of a thing is exactly $6.022\,140\,76\times10^{23}$ of it. The unit is written \unit{mol}. How many moles you have is the **amount of substance** $n$, or the amount for short. The **Avogadro constant** $N_\mathrm{A} = \const[4]{N_A}$ is the number of things in each mole. So $N$ things and their amount $n$ belong together by
$$ N = n\,N_\mathrm{A}. $$ {#eq:mol-count}
:::

Read @eq:mol-count with eggs: 3 dozen times 12 in each dozen are 36 eggs. With atoms: $\qty{3}{mol} \times \const[4]{N_A} = 1.8\times10^{24}$ atoms. The step is the same, only the number is larger.

And how large is it? Let all people of the Earth, 8.2 thousand million of them [@un2024], count together. Everyone counts one thing in each second, day and night. In the first second they have more than eight thousand million. In @fig:mol-how-long-to-count you can follow them. After 2026 years they have less than a thousandth of a mole. They are ready after 2.3 million years.

::: figure fig:mol-how-long-to-count {fig=p1-02-how-long-to-count width=1}
All people count, one thing each second. Every mark on the ruler is a hundred times more than the one before. Calculated for 8.2 thousand million people.
:::

Now put this number on a kitchen table. In @fig:mol-one-mole-of-six-things each cube has one mole. The mole of water is a small sip, 18 g. The mole of sugar is a third of a kilogram. The number of molecules is the same, and the mass is 19 times as large.

::: figure fig:mol-one-mole-of-six-things {fig=p1-02-one-mole-of-six-things width=1}
One mole of six things, each pressed into a cube without gaps, beside a coin of one euro. All are drawn to one scale. The masses come from the table of atomic masses, and the edges are calculated with densities from PubChem [@pubchem2026].
:::

Where do the masses come from? A molecule of water has two atoms of hydrogen and one of oxygen, so it weighs $2 \times 1.008 + 15.999 = 18.015$ u. By @eq:mol-gram-bridge one mole of water weighs 18.015 g. For sugar, $\ce{C12H22O11}$, the sum is 342.30 u and the mole weighs 342.30 g. The bridge works for a molecule as it does for an atom, because the factor $a$ cancels whatever it is.

::: pitfall pit:mol-mole-of-what (A mole of what?)
"One mole of oxygen" can be two things. One mole of oxygen *atoms* weighs 16.00 g. One mole of oxygen *molecules*, $\ce{O2}$, weighs 32.00 g, because each molecule has two atoms. A dozen gloves and a dozen pairs of gloves have the same trouble. So always say what you count, or write the formula: \qty{1}{mol} of $\ce{O2}$. @fig:mol-atom-molecule-mole shows three answers.
:::

::: figure fig:mol-atom-molecule-mole {fig=p1-02-atom-molecule-mole width=1}
Six units in each box, and three kinds of unit. Table salt has no molecules. There we count pairs, one small sodium ion with one large chloride ion. The sizes are not to scale.
:::

## From grams to moles to particles

You now have two steps, and each is a division or a multiplication that you know from the coins.

1. From grams to moles: divide the mass by the mass of one mole.
2. From moles to particles: multiply by $N_\mathrm{A}$.

To go back, turn each step around. Try them on the teaspoon of salt from the start of the chapter.

::: example ex:mol-salt-spoon (How many ions are in a teaspoon of salt?)
The spoon holds $m = \qty{5.00}{g}$ of $\ce{NaCl}$. One pair of ions weighs $22.990 + 35.45 = 58.44$ u, so one mole of pairs weighs 58.44 g. The amount is
$$ n = \frac{\qty{5.00}{g}}{\qty{58.44}{g/mol}} = \qty{0.0856}{mol}. $$
The number of pairs is
$$ N = n\,N_\mathrm{A} = \frac{\qty{5.00}{g}}{\qty{58.44}{g/mol}} \times \const[4]{N_A} = 5.15\times10^{22}. $$
Each pair has two ions, so there are $1.03\times10^{23}$ ions in the spoon.
:::

What did you vote for? A million million times the number of people is $8\times10^{21}$. The spoon has more than ten times that, so the third answer was right. @fig:mol-three-views-mole has the spoon in the three ways that a chemist looks at it.

::: figure fig:mol-three-views-mole {fig=p1-02-three-views-mole width=1}
Five grams of salt in three views. The mole joins them: you weigh on the left, and you count in the middle. The ions in the middle are not to scale.
:::

A small amount like \qty{0.0856}{mol} is nothing strange. It is a part of a mole, as four eggs are a third of a dozen.

::: example ex:mol-sugar-cube (A lump of sugar)
A lump of sugar has $m = \qty{4.00}{g}$, and one mole of $\ce{C12H22O11}$ weighs 342.30 g. So
$$ n = \frac{\qty{4.00}{g}}{\qty{342.30}{g/mol}} = \qty{0.01169}{mol}, \qquad N = \frac{\qty{4.00}{g}}{\qty{342.30}{g/mol}} \times \const[4]{N_A} = 7.04\times10^{21}. $$
The lump is almost as heavy as the spoon of salt, but it has far fewer units, because each of them is heavy.
:::

::: example ex:mol-nail (An iron nail)
A nail weighs $m = \qty{5.0}{g}$. We take it as pure iron, 55.845 g for a mole. Then
$$ n = \frac{\qty{5.0}{g}}{\qty{55.845}{g/mol}} = \qty{0.090}{mol}, \qquad N = \frac{\qty{5.0}{g}}{\qty{55.845}{g/mol}} \times \const[4]{N_A} = 5.4\times10^{22}. $$
The mass has two digits, so the results have two.
:::

Go back to your three predictions. One mole of water and one mole of sugar have the same number of molecules, because that is what the word means. The sugar has more mass, 342.30 g against 18.015 g. It also has more atoms: 45 in each molecule, and water has 3. If you wrote that the sugar has more molecules, you thought of the mole as a mass. It is a count.

## What was fixed in 2019

Why does the definition have the digits 6.022 140 76 and then stop? People chose it so. From 1971 on the number was tied to carbon. One mole had as many units as there are atoms in 12 g of carbon-12, one of the kinds of carbon [@cgpm1971]. That number had to be measured, and each better measurement moved it a little. Since 20 May 2019 it is the other way round. The number is fixed, and nobody can measure it better [@cgpm2018].

What is measured now is the mass of the atoms in grams. So the digits in u and in grams agree, but not for ever and not by law. Today one mole of carbon-12 weighs 12.000 000 0126 g, and one atom weighs 12 u exactly [@codata2022]. The two differ by one part in a thousand million. No balance in this book will notice.

::: check chk:the-mole
1. How many molecules are in \qty{0.50}{mol} of water? How many atoms?
2. What does \qty{0.10}{mol} of copper weigh?
3. A glass has 180 g of water. What is the amount of water in it?
4. Which has more atoms: 10 g of iron or 10 g of copper? Answer first without a calculator.
5. Somebody says: "I have one mole of hydrogen." What do you ask before you write down its mass?
:::
