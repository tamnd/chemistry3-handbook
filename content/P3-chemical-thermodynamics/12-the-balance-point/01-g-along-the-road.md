---
title: G along the road
---

We need a reaction to think with. Take carbon monoxide and steam:
$$ \ce{CO(g) + H2O(g) <=> CO2(g) + H2(g)}. $$ {#eq:ext-shift}
Volume P2 met it in a works that makes hydrogen (@ex:far-shift). It suits us because all four substances are gases, one molecule of each takes part, and the tables know all four well. In the trade its name is the water-gas reaction, after the gas that steam makes on glowing coal.

Carbon monoxide has no smell, and it kills [@epaco2026]. So charcoal never burns in a house, a garage or a tent, and here the gas is on paper only.

One mole of carbon monoxide and one mole of steam are in a cylinder under a piston. The temperature is held at 1000 K and the pressure at 1 bar, so heat and volume work may cross the border, but no matter does. A catalyst inside lets the reaction run both ways. Its own state does not change, so it brings nothing to the account. We treat the gases as ideal.

## One number for the whole mixture {#sec:ext-road}

How many numbers describe this mixture? There are four amounts. But when one mole of $\ce{CO}$ has gone, one mole of steam has gone with it, and one mole each of $\ce{CO2}$ and $\ce{H2}$ has come. So one number is enough. It is the extent of reaction $\xi$, which Volume P2 defined with the stoichiometric numbers (@def:eqp-extent):
$$ n_\mathrm{B} = n_{\mathrm{B},0} + \nu_\mathrm{B}\,\xi. $$ {#eq:ext-amounts}
Here $n_{\mathrm{B},0}$ is the amount of the substance B at the start. $\nu_\mathrm{B}$ is −1 for $\ce{CO}$ and $\ce{H2O}$ and +1 for $\ce{CO2}$ and $\ce{H2}$.

Think of $\xi$ as a place on a road. At the left end, $\xi = 0$, there is only $\ce{CO}$ and steam. At the right end, at 1 mol, there is only $\ce{CO2}$ and hydrogen. Each mixture that the cylinder can hold is one point between them, and there are no others. @fig:ext-road-of-extent shows five of them.

::: figure fig:ext-road-of-extent {fig=p3-12-road-of-extent width=1}
Five points on the road from one mole of $\ce{CO}$ with one mole of steam to one mole of $\ce{CO2}$ with one mole of hydrogen. The sum stays at 2 mol.
:::

The question "which way does the reaction go?" is now a question about a road. Is it left or right of here that the ground is lower?

## The slope {#sec:ext-slope}

The ground is the Gibbs energy of all that is in the cylinder. We write $G_\mathrm{sys}$ for it, in kilojoule, so that nobody takes it for a value per mole. Chapter 7 has the equation for its change when amounts change.

::: derivation der:ext-slope (The slope of the Gibbs energy along a reaction)
The system is closed, and its temperature and pressure are constant. One reaction can happen in it. The only work is that of the pressure.

*Step 1.* Begin with @eq:pot-dg. Because $\mathrm{d}T = 0$ and $\mathrm{d}p = 0$, only the terms with the amounts stay:
$$ \mathrm{d}G_\mathrm{sys} = \sum_\mathrm{B}\mu_\mathrm{B}\,\mathrm{d}n_\mathrm{B}. $$

*Step 2.* No matter crosses the border, so amounts change only by the reaction. In @eq:ext-amounts the $n_{\mathrm{B},0}$ are fixed numbers. A small step on the road therefore gives
$$ \mathrm{d}n_\mathrm{B} = \nu_\mathrm{B}\,\mathrm{d}\xi. $$

*Step 3.* Put step 2 into step 1. The same $\mathrm{d}\xi$ stands in each term, so it goes in front:
$$ \mathrm{d}G_\mathrm{sys} = \Bigl(\sum_\mathrm{B}\nu_\mathrm{B}\,\mu_\mathrm{B}\Bigr)\,\mathrm{d}\xi. $$

*Step 4.* Divide by $\mathrm{d}\xi$. The left side is then the slope of $G_\mathrm{sys}$ along the road, and we call it $\Delta G$:
$$ \Delta G = \left(\frac{\partial G_\mathrm{sys}}{\partial \xi}\right)_{T,p} = \sum_\mathrm{B}\nu_\mathrm{B}\,\mu_\mathrm{B}. $$ {#eq:ext-slope}

*Step 5.* A closed system at constant temperature and pressure can only lower its $G$ by itself (Chapter 6). So $\Delta G\,\mathrm{d}\xi < 0$ for each step that happens. Where $\Delta G$ is negative, $\mathrm{d}\xi$ is positive and the reaction goes to the right. Where $\Delta G$ is positive, it goes to the left. Where $\Delta G$ is zero, no small step in either direction lowers $G_\mathrm{sys}$.
:::

::: lean der:ext-slope
**A computer checked this.** Lean checked @eq:ext-slope for a mixture of ideal gases, with any number of substances, where no gas is used up. Its prices change along the road, and Lean found that all these changes together add nothing. For other mixtures it checked nothing. There the slope stands on @eq:pot-dg, as in step 1.
:::

For our reaction the sum has four terms:
$$ \Delta G = \mu(\ce{CO2}) + \mu(\ce{H2}) - \mu(\ce{CO}) - \mu(\ce{H2O}). $$
In words, $\Delta G$ is the price of the products minus the price of the reactants, all at the prices of *this* mixture.

The sign $\Delta$ needs a warning. It looks like a difference between the end and the start of the road, and it is not that. It is a slope at one point. You can also read it as a real change, if the cylinder is so large that one mole of reaction does not alter the mixture. That is how P2 thought of it. The unit fits both: $G_\mathrm{sys}$ is in kJ, $\xi$ in mol, and so $\Delta G$ is in kJ/mol. The mole is one mole of the reaction as we wrote it. @fig:ext-slope-along-the-road puts the road and its slope one over the other.

::: figure fig:ext-slope-along-the-road {fig=p3-12-slope-along-the-road width=1}
Above, the Gibbs energy of the cylinder at 1000 K and 1 bar along the road, counted from the four gases unmixed. Below, its slope. The slope is zero where the curve is lowest. Computed from the JANAF tables [@janaf1998].
:::

On the left the slope is negative and the ground falls to the right. Then the slope climbs through zero, and behind that point the ground rises. Nothing in the lower picture is new. It holds the same facts as the upper one, told as a slope.

## Two prices that meet {#sec:ext-two-prices}

Chapter 7 had two rooms and one substance. Matter went to the room with the lower price, its own price rose there, and in the end both prices were equal. A reaction is the same story with two groups in the place of two rooms. Here one mole of $\ce{CO}$ with one mole of $\ce{H2O}$ can become one mole of $\ce{CO2}$ with one mole of $\ce{H2}$.

What are the prices? For each gas we have $\mu_\mathrm{B} = \mu^\circ_\mathrm{B} + RT\ln(p_\mathrm{B}/p^\circ)$. The starts $\mu^\circ_\mathrm{B}$ need a common zero. The tables put it at the elements: carbon as graphite, $\ce{H2}$ and $\ce{O2}$ at 1 bar, all at the temperature in question. With this choice $\mu^\circ_\mathrm{B}$ is the Gibbs energy of formation. At 1000 K the JANAF tables have −200.275 kJ/mol for $\ce{CO}$, −192.590 for steam and −395.886 for $\ce{CO2}$. Hydrogen is an element and has zero [@janaf1998].

At the point $\xi = \qty{0.1}{mol}$, the cylinder holds 0.9 mol each of the reactants and 0.1 mol each of the products, 2 mol in all. So the partial pressures are 0.45 and 0.05 bar. With $RT = \qty{8.314}{kJ/mol}$ at 1000 K,
$$ \mu(\ce{CO}) + \mu(\ce{H2O}) = -\qty{200.275}{} - \qty{192.590}{} + 2 \times \qty{8.314}{} \times \ln \qty{0.45}{} = \qty{-406.1}{kJ/mol}, $$
$$ \mu(\ce{CO2}) + \mu(\ce{H2}) = -\qty{395.886}{} + 0 + 2 \times \qty{8.314}{} \times \ln \qty{0.05}{} = \qty{-445.7}{kJ/mol}. $$
The products are cheaper by 39.6 kJ/mol. So here $\Delta G = \qty{-39.6}{kJ/mol}$, and the reaction goes to the right.

What happens to the two prices further along the road? @fig:ext-two-potentials-meet follows them to the other end.

::: figure fig:ext-two-potentials-meet {fig=p3-12-two-potentials-meet width=1}
The sum of the chemical potentials on each side of the reaction, along the road at 1000 K and 1 bar. The reactants get cheaper as they get rare, and the products get costlier. The gap between the two lines is $\Delta G$. They meet at 0.545 mol.
:::

As the reaction goes on, $\ce{CO}$ and steam get rare, and their prices fall. $\ce{CO2}$ and hydrogen collect, and their prices rise. At 0.545 mol both sides cost −417.5 kJ/mol. There is nothing to gain any more, in either direction. That is the balance.

Come from the other end, with pure $\ce{CO2}$ and $\ce{H2}$, and you walk the same road from the right. You arrive at the same point. So the balance does not remember where it came from.

::: example ex:ext-which-way (Which way does this mixture go?)
A gas at 1000 K has $\ce{CO}$ and steam at 0.1 bar each, and $\ce{CO2}$ and hydrogen at 0.4 bar each. The system is this gas in a closed cylinder with a catalyst, and @eq:ext-shift can run in it. Which way does it go?

The prices of the two sides are
$$ \mu(\ce{CO}) + \mu(\ce{H2O}) = -\qty{392.865}{} + 2 \times \qty{8.314}{} \times \ln \qty{0.1}{} = \qty{-431.2}{kJ/mol}, $$
$$ \mu(\ce{CO2}) + \mu(\ce{H2}) = -\qty{395.886}{} + 2 \times \qty{8.314}{} \times \ln \qty{0.4}{} = \qty{-411.1}{kJ/mol}. $$
So $\Delta G = -411.1 - (-431.2) = \qty{+20.0}{kJ/mol}$. It is positive, and the reaction as written goes to the left: $\ce{CO2}$ and hydrogen turn back into $\ce{CO}$ and steam.

*Second way.* Turn the equation around, and ask again. For $\ce{CO2 + H2 <=> CO + H2O}$ all stoichiometric numbers change their sign, so $\Delta G = \qty{-20.0}{kJ/mol}$, and this reaction goes to the right. It is the same event under another name. $\Delta G$ belongs to an equation, and you must say which one.
:::

## Level ground and a stuck cart {#sec:ext-stuck}

The slope tells where a mixture goes *if it can go*. Take the catalyst out of the cylinder and cool the gases to 25 °C. The slope at the start of the road is steeper than before, and still nothing happens. $\ce{CO}$ and water vapour stand side by side for years. The cart is on a slope, but its wheels are locked.

So a mixture that does not change may be in one of two states. It may be at the lowest point, where the slope is zero. Or it may be stuck somewhere on the slope. From outside the two look alike. How can you tell them apart? Give it a catalyst, or start from the other end of the road. A mixture in balance stays, and it is reached from both sides. A stuck one moves, or each side stops at a place of its own.

Volume P4 deals with the locked wheels. In this chapter we ask only where the lowest point is.

::: check chk:g-along-the-road
1. @fig:ext-check-which-way shows $G_\mathrm{sys}$ along some reaction, with three marks. Which way does the reaction go at each mark, and at which of them is $|\Delta G|$ largest?
2. In the cylinder of this section $\xi$ is 0.9 mol. The products cost −409.2 kJ/mol and the reactants −442.7 kJ/mol. What is $\Delta G$, and what happens?
3. Someone writes "$\Delta G$ is zero at balance, so the products and the reactants have the same Gibbs energy of formation". What is wrong?
4. A book has stood on a shelf for a hundred years, and its paper is still paper. Is the book in balance with the oxygen of the air? Which common event gives you the answer?
:::

::: figure fig:ext-check-which-way {fig=p3-12-check-which-way width=0.85}
For question 1. The Gibbs energy along a reaction, with three points.
:::
