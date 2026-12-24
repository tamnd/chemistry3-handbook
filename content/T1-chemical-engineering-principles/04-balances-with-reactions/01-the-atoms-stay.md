---
title: The atoms stay
---

A box gets 100 mol of nitrogen and 240 mol of hydrogen in each second. A part of it becomes ammonia. You count what comes out, and you find 300 mol. So 40 mol are missing. Is there a leak?

## Molecules or atoms? {#sec:rxb-molecules-or-atoms}

Look at the equation, and count the molecules on both sides:
$$ \ce{N2 + 3H2 -> 2NH3} . $$
Four molecules go in, and two come out. Nothing has leaked. Two molecules are gone, and nobody can find them, because they are not anywhere. Molecules are not kept in a reaction. They are taken apart, and others are put together.

::: figure fig:rxb-look-here-first {fig=t1-04-look-here-first width=1}
Look here first. Molecules go in, *other* molecules come out. The atoms are the same ones.
:::

What was not taken apart are the atoms. A reaction moves them from one molecule to another, and it cannot make one or lose one (@fig:rxb-look-here-first). You used this in Volume P2 when you balanced equations (@sec:eqp-same-atoms). In a plant it becomes a tool for streams, and @fig:rxb-atoms-stay shows it for our box.

::: figure fig:rxb-atoms-stay {fig=t1-04-atoms-stay width=1}
The same box, counted twice. Above, the molecules: four in, two out. Below, the atoms: two of nitrogen and six of hydrogen, on both sides.
:::

Say it in one short line, and keep it for the whole chapter: **the atoms stay, the molecules do not.**

::: definition def:rxb-atom-balance (Atom balance) {lean="none: a definition, with nothing to prove"}
Let $a_\mathrm{EJ}$ be the number of atoms of the element E in one molecule of the substance J. An **atom balance** says that a steady box gives out as many atoms of E as it takes in:
$$ \sum_\mathrm{J} a_\mathrm{EJ}\, \dot n_\mathrm{J,in} = \sum_\mathrm{J} a_\mathrm{EJ}\, \dot n_\mathrm{J,out} . $$ {#eq:rxb-atoms}
There is one such line for each element.
:::

The sum looks harder than it is. Go through the table of streams from substance to substance, multiply each flow by the atoms in the molecule, and add. For the hydrogen of our box this is $2 \times 240 = 480$ mol of atoms going in.

*Steady* is the same word as in Chapter 3 (@def:mbl-steady-state): nothing piles up in the box. If carbon stays behind as soot on a wall, the carbon that goes in is more than the carbon that comes out. The difference is on the wall.

## Which rows of a table must close? {#sec:rxb-rows-that-close}

Here is the whole box, for one second. We made up the numbers.

| | In | Out | Must it close? |
| ---------------------- | ---: | ---: | ------------------ |
| nitrogen $\ce{N2}$, mol | 100 | 80 | no |
| hydrogen $\ce{H2}$, mol | 240 | 180 | no |
| ammonia $\ce{NH3}$, mol | 0 | 40 | no |
| **all molecules, mol** | 340 | 300 | no |
| **N atoms, mol** | 200 | 200 | yes |
| **H atoms, mol** | 480 | 480 | yes |
| **mass, kg** | 3.285 | 3.285 | yes |

::: figure fig:rxb-rows-that-must-close {fig=t1-04-rows-that-must-close width=1}
The table of the box, with a tick at each row that has to close. The rows of the atoms and the row of the mass have one. The rows of the molecules have none.
:::

The rows of the molecules do not close, and they need not (@fig:rxb-rows-that-must-close). The rows of the atoms close, because atoms go through. And the mass closes, because it is the mass of the atoms. If all atoms close, the mass must close, too. The other way round is not safe: a total mass can agree while two faults hide each other. This happened to Antoine Lavoisier when he wrote the account of sugar that turns into wine. His total was perfect, but some oxygen was missing and there was too much hydrogen (@sec:rxb-first-line).

There is one more kind of row that must close: a substance that goes through and does *not react*. You will use it in @sec:rxb-chimney, where the nitrogen of the air does you a great favour.

And is the row of all molecules never equal? Sometimes it is, by chance. In $\ce{CH4 + 2O2 -> CO2 + 2H2O}$ three molecules go in and three come out. This makes the wrong idea so strong: it works for the flame of a stove, and then it fails for ammonia.

## Two arrows inside the box {#sec:rxb-made-and-used}

You can keep the substances, if you like. Then you have to pay for it with two more terms, those from Chapter 3 (@thm:mbl-general):
$$ \text{in} + \text{made} = \text{out} + \text{used up} . $$ {#eq:rxb-made}

::: figure fig:rxb-made-and-used {fig=t1-04-made-and-used width=1}
The box with two arrows that no pipe carries. Inside the dotted line hydrogen is used up and ammonia is made. For the atoms these two arrows do not exist.
:::

For the ammonia it reads $0 + 40 = 40 + 0$. For the hydrogen it reads $240 + 0 = 180 + 60$. The two new terms cross no line. No meter sits on them, because they are not in a pipe (@fig:rxb-made-and-used). You only know them through the others.

So you have a choice in each task. Balance the *atoms*, and the two inner arrows are gone. Or balance the *substances*, and find out what is made and what is used up. @sec:rxb-one-number shows that these two arrows are not free: one number rules them all. In @sec:rxb-how-many-new you decide which way is shorter.

## Why the smoke is heavier {#sec:rxb-heavier-smoke}

::: example ex:rxb-heavier-smoke (One kilogram of gas, and its smoke)
*The question.* 1.000 kg of methane burns with exactly the oxygen that it needs. How much oxygen is this, and how much carbon dioxide and water come out? We take natural gas as pure methane, which is a simplification.

*The line* goes round the flame. *The basis* is 1.000 kg of methane:
$$ n = \frac{\qty{1.000}{kg}}{\qty{0.016043}{kg\per mol}} = \qty{62.33}{mol} . $$

*Atom by atom.* The carbon leaves as $\ce{CO2}$, so there are 62.33 mol of it. The hydrogen leaves as water. There are $4 \times 62.33$ mol of H atoms and two in each water, so there are 124.7 mol of water. These two need $2 \times 62.33 + 124.7 = 249.3$ mol of O atoms, which are 124.7 mol of $\ce{O2}$.

*The masses.*

| | Amount | Mass |
| ------------------------- | ------: | ------: |
| *in:* methane | 62.33 mol | 1.000 kg |
| oxygen | 124.7 mol | 3.989 kg |
| *out:* carbon dioxide | 62.33 mol | 2.743 kg |
| water | 124.7 mol | 2.246 kg |

*Check* with the mass, which we have not used: $1.000 + 3.989 = 4.989$ kg, and $2.743 + 2.246 = 4.989$ kg.
:::

::: figure fig:rxb-heavier-smoke-bars {fig=t1-04-heavier-smoke-bars width=1}
The masses for one kilogram of methane. The two bars are equally long. The dark parts are what the oxygen brought.
:::

There is the block that was missing. The fuel brings 1 kg, and the air brings 4 kg of oxygen. Of the 2.74 kg of carbon dioxide only 0.75 kg is carbon from the gas (@fig:rxb-heavier-smoke-bars). The other 2.00 kg came in through the air opening, and nobody paid for it or looked at it. One tonne of gas gives 2.74 tonnes of carbon dioxide, and now you can say it without a table: a molecule of methane has the mass 16, a molecule of carbon dioxide has 44, and one becomes the other.

In a chimney there is even more. Air is mostly nitrogen, and it goes up with the rest. @sec:rxb-enough-air counts it.

::: figure fig:rxb-check-what-closes {fig=t1-04-check-what-closes width=1}
Check question. A table of streams for a flame that burns hydrogen in air. Which rows have to close?
:::

::: check chk:rxb-atoms-stay
1. Answer the question of @fig:rxb-check-what-closes.
2. The reaction $\ce{2H2O -> 2H2 + O2}$ runs in a box. 10 mol of water go in, and all of it reacts. How many moles come out? Is this a leak?
3. A log of wood weighs 5 kg, and the ash in the morning weighs 50 g. A child says that the rest has become nothing. Where is it? Is the smoke lighter or heavier than 4.95 kg?
4. A boiler takes in 75 kg of carbon in an hour, and 74 kg leave as carbon dioxide. Name two places where the last kilogram may be.
:::
