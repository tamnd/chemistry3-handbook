---
title: Moles in a pipe
---

Why would anybody count molecules in a pipe? A dairy does not. It buys and sells kilograms. But as soon as something *reacts*, molecules meet one by one, and the kilograms no longer tell you how many partners each one finds. Then you count the flow in moles.

::: definition def:ucf-molar-flow (Molar flow) {lean="none: a definition, with nothing to prove"}
When the amount $n$ of a substance passes a place in the time $t$, the **molar flow** there is
$$ \dot n = \frac{n}{t} . $$ {#eq:ucf-molar-flow}
A mass flow divided by the molar mass is a molar flow: $\dot n = \dot m/M$.
:::

::: figure fig:ucf-three-views-flow {fig=t1-02-three-views-flow width=1}
One tap, three ways to say it. Left: what you see. Middle: the molecules that come along, drawn far too large and far too few. Right: the flow in its three units.
:::

The tap of @ex:ucf-tap gives 0.125 L of water in each second. That is 124.8 g, and with 18.015 g for each mole
$$ \dot n = \frac{\qty{124.8}{g/s}}{\qty{18.015}{g/mol}} = \qty{6.93}{mol/s} . $$
In molecules it is about $4\times10^{24}$ in each second, a number with 25 digits (@fig:ucf-three-views-flow). Nobody can say it, and this is why there are moles.

::: example ex:ucf-tonne-a-day (One tonne in a day)
*The question.* A small plant makes one tonne of ammonia in a day. How many moles is that in each second?

*The day.* It has $24 \times 3600 = 86{,}400$ seconds.

*The moles.* One mole of \ce{NH3} weighs 17.031 g, and one tonne is 1,000,000 g:
$$ \dot n = \frac{\qty{1000000}{g}}{\qty{17.031}{g/mol} \times \qty{86400}{s}} = \qty{0.680}{mol/s} . $$

*Look back.* A tonne in a day sounds like a lot. It is about 12 g in a second, the mass of two or three coins. Large plants look calmer when you count them by the second.
:::

## Two ways to share a mixture {#sec:ucf-two-shares}

Air has 78 percent of nitrogen. Or is it 76? Both numbers stand in books, and both are right. The first one counts molecules, and the second one weighs them.

For each substance in a mixture there are two shares. Its *mass fraction* $w$ is its mass divided by the mass of everything. Its *mole fraction* is its amount divided by the amount of everything. For a liquid we write it as $x$, and for a gas as $y$. For a thin gas the mole fraction is also the share of the volume, because each mole fills the same room. So "percent by volume" on a gas means percent by moles.

::: figure fig:ucf-heavy-few {fig=t1-02-heavy-few width=1 interactive=ucf-mix-composition}
Ten atoms of helium and two of neon. The two are a sixth of the atoms and half of the mass, because each one weighs five times as much. In the moving version you add atoms, and the two bars follow.
:::

In @fig:ucf-heavy-few you can see why they differ. A few heavy ones can weigh as much as many light ones. If all molecules had the same mass, the two shares would be equal. They are never far apart in air, because nitrogen and oxygen weigh nearly the same.

## From moles to mass, and back {#sec:ucf-change-a-table}

The change always goes the same way. Take 100 mol, or 100 g. Write a table. In the middle column each row is multiplied by its own molar mass, or divided by it. Then add up and make shares.

::: example ex:ucf-air (Air, by moles and by mass)
*The question.* Dry air has 78.08 percent of nitrogen, 20.95 of oxygen, 0.93 of argon and 0.04 of carbon dioxide, by moles [@nasaearthfacts2026]. What are the shares by mass? What does one mole of air weigh?

*There.* Take 100 mol of air. Multiply each row by its molar mass:

| Gas | In 100 mol, mol | Molar mass, g/mol | Mass, g | Share by mass, percent |
| --- | ---: | ---: | ---: | ---: |
| \ce{N2} | 78.08 | 28.014 | 2187.3 | 75.5 |
| \ce{O2} | 20.95 | 31.998 | 670.4 | 23.1 |
| \ce{Ar} | 0.93 | 39.95 | 37.2 | 1.3 |
| \ce{CO2} | 0.04 | 44.009 | 1.8 | 0.1 |
| *sum* | 100.00 | | 2896.6 | 100.0 |

100 mol weigh 2896.6 g. So one mole of dry air weighs 28.97 g.

*And back.* Somebody gives you only the last column. Take 100 g and divide each row by its molar mass. The nitrogen is
$$ \frac{\qty{75.5}{g}}{\qty{28.014}{g/mol}} = \qty{2.695}{mol} . $$
In the same way the oxygen gives 0.722 mol, the argon 0.033 mol and the carbon dioxide 0.002 mol. The sum is 3.452 mol, and the nitrogen has $2.695/3.452 = 78.1$ percent of it. You are back.

*Look back.* Which gas gained when you went from moles to mass? The ones that are heavier than 28.97 g: oxygen, argon, carbon dioxide. Nitrogen is lighter than the mean, and it lost.
:::

::: figure fig:ucf-air-by-moles-and-mass {fig=t1-02-air-by-moles-and-mass width=1}
The same dry air as two bars. The upper one counts molecules, the lower one weighs them. Oxygen grows, nitrogen shrinks, and nothing has happened to the air.
:::

You can use @fig:ucf-table-of-change as a form for every mixture. Go from left to right to come from moles to mass. Go from right to left to come back. The only thing that you must never do is change one row and leave the others: the *sum* changes as well, and each share is a share of the new sum.

::: figure fig:ucf-table-of-change {fig=t1-02-table-of-change width=1}
The form for a change of composition, row by row. To the right you multiply each row by its own molar mass, to the left you divide.
:::

::: example ex:ucf-sea (Salt in the sea)
*The question.* Sea water has about 3.5 percent of salt by mass [@wikipediaseawater2026]. How many units of \ce{NaCl} are there for 1000 molecules of water? We count all of the salt as \ce{NaCl}, although the sea has other salts, too.

*The masses.* 1000 g of sea water have 35 g of salt and 965 g of water.

*The moles.* One mole of \ce{NaCl} weighs 58.44 g:
$$ \frac{\qty{35}{g}}{\qty{58.44}{g/mol}} = \qty{0.599}{mol} \qquad\text{and}\qquad \frac{\qty{965}{g}}{\qty{18.015}{g/mol}} = \qty{53.57}{mol} . $$

*The ratio.* For 1000 mol of water there are $1000 \times 0.599/53.57 = 11.2$ mol of \ce{NaCl}.

*Look back.* By mass it is 3.5 percent, by moles about 1.1 percent. A thing that weighs three times as much as a water molecule needs only a third of the number.
:::

## One molar mass for a whole mixture {#sec:ucf-mean-molar-mass}

You have used a strange number: "one mole of air weighs 28.97 g". There is no molecule of air. The number is a mean, and each gas counts in it as often as it is there:
$$ \bar M = y_1 M_1 + y_2 M_2 + \dots $$ {#eq:ucf-mean-molar-mass}

::: figure fig:ucf-mean-molar-mass {fig=t1-02-mean-molar-mass width=1}
The mean as a point of balance. Each gas sits on the beam at its molar mass, and its weight on the beam is its share by moles. The beam rests at 28.97.
:::

Think of a beam with weights, as in @fig:ucf-mean-molar-mass. The heavy block of nitrogen sits at 28, the smaller one of oxygen at 32. The beam is at rest when you hold it at 28.97, close to the nitrogen. If you know the mean, you can change a whole gas stream between kilograms and moles in one step, and you need not go through the rows.

::: figure fig:ucf-check-which-is-larger {fig=t1-02-check-which-is-larger width=1}
For question 1 below. Three gas mixtures. The number at each kind of atom or molecule is its mass in g for one mole.
:::

::: check chk:ucf-moles-in-a-pipe
1. In each box of @fig:ucf-check-which-is-larger, look at the dark particles. Is their share by mass larger than their share by moles, smaller, or equal? Do not calculate.
2. A stream has 36 kg of water in an hour. How many moles is that in an hour?
3. Why is there no difference between percent by volume and percent by moles in a thin gas?
4. One mole of helium weighs 4.0 g and one mole of air 29.0 g. A balloon has 90 percent of helium by moles, and the rest is air. What does one mole of the mixture weigh?
:::
