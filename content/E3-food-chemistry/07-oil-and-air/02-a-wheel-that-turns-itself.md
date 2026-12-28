---
title: A Wheel That Turns Itself
---

You have met this wheel before. In O1 a carbon radical met oxygen, became a peroxyl radical, took a hydrogen atom from the next molecule and left a carbon radical behind (@sec:rad-oxygen). That was one turn. What do a thousand turns look like, and who gives the wheel its first push?

## Start, turn, stop {#sec:oil-start-turn-stop}

Write $\ce{RH}$ for a chain of a fatty acid with one hydrogen atom that sits loosely. The whole reaction has three kinds of steps.

*The start.* Something takes a hydrogen atom away and leaves $\ce{R^.}$. It may be light, a trace of a metal, or an old peroxide that breaks. We write $R_\mathrm{i}$ for the rate of the start. It counts the new radicals in each litre in each second. In a fresh oil it is tiny.

*The turn.* These are the two steps that repeat:
$$ \begin{aligned} &\ce{R^. + O2 -> ROO^.} && \text{fast} \\ &\ce{ROO^. + RH -> ROOH + R^.} && \text{slow} \end{aligned} $$

*The stop.* Two peroxyl radicals meet, and nothing is left that has a single electron:
$$ \ce{2 ROO^.} \longrightarrow \text{products without a single electron}. $$

::: figure fig:oil-wheel {fig=e3-07-wheel-of-the-chain width=1 interactive=wheel-of-the-chain}
The wheel. An arrow with half a head moves one electron. Oxygen and $\ce{RH}$ go in, a hydroperoxide comes out, and the radical is there again.
:::

Follow @fig:oil-wheel once with your finger, and count at the end. One $\ce{O2}$ has gone in and one $\ce{RH}$ has gone in. One $\ce{ROOH}$ has come out. The radical that began the turn is back, on another molecule of oil. So each radical that comes into the oil does not spoil one molecule. It spoils one in each turn, until it meets another radical.

The first step is so fast that it does not set the pace. A carbon radical in an oil with air in it has found its oxygen in less than a millionth of a second. So nearly all of the radicals that you would find in the oil at any moment are $\ce{ROO^.}$. The wheel waits at the second step, where a hydrogen atom must be pulled off.

## How many turns? {#sec:oil-how-many-turns}

The number of turns for each start is the *chain length* (@def:whl-chain-length). Do not mix it up with the length of the fatty acid. For oil without any protection one can compute it. Let $k_\mathrm{p}$ be the rate constant of the slow step and $2k_\mathrm{t}$ the one of the stop. When as many radicals are lost as are made, then $R_\mathrm{i} = 2k_\mathrm{t}[\ce{ROO^.}]^2$ (@def:nev-steady-state). So
$$ [\ce{ROO^.}] = \sqrt{\frac{R_\mathrm{i}}{2k_\mathrm{t}}}, \qquad \text{rate of the turn} = k_\mathrm{p}[\ce{RH}]\sqrt{\frac{R_\mathrm{i}}{2k_\mathrm{t}}}. $$ {#eq:oil-free-wheel}

::: example ex:oil-turns (How many turns before two radicals meet?)
**A model oil without protection.** *Sunflower oil has about 2.15 mol of linoleic acid in a litre. Take the rate constants of methyl linoleate at 30 °C, $k_\mathrm{p} = 62$ and $2k_\mathrm{t} = 8.8 \times 10^6$ L/(mol s) [@baschieri2021], and $R_\mathrm{i} = \qty{2e-9}{mol/(L s)}$. How many turns does each radical give? How long does it take until one linoleic acid in a hundred is a hydroperoxide?*

*Solution.* The radicals settle at
$$ [\ce{ROO^.}] = \sqrt{\frac{2 \times 10^{-9}}{\qty{8.8}{} \times 10^{6}}} = \qty{1.5e-8}{mol/L}. $$
The turns make $62 \times 2.15 \times 1.5 \times 10^{-8} = \qty{2.0e-6}{mol}$ of hydroperoxide in a litre in each second. That is $2.0 \times 10^{-6}/(2 \times 10^{-9}) = 1000$ times as many as there are starts. So each radical gives about 1000 turns.

One percent of 2.15 mol/L is 0.0215 mol/L. This takes $0.0215/(2.0 \times 10^{-6}) = \qty{10700}{s}$, or 3 hours.

*Check.* Without the chain, one start would spoil one molecule, and the same damage would take 3000 hours, or four months. Three hours is much faster than a bottle in a kitchen. That is as it should be. The model oil has no protection, and all of it touches the air. A rate that nobody sees in a kitchen tells you that a real oil has something in it that holds the wheel.
:::

::: figure fig:oil-one-start {fig=e3-07-one-start-many-products width=1}
One radical and a long row of hydroperoxides. The model oil makes about 1000 for each start, and 24 are drawn. Drawn as an idea.
:::

Look at the square root in @eq:oil-free-wheel. If you double the starts, the wheel runs only 1.4 times as fast, for more radicals also find each other more often. The root also works in the other direction. If you want to cut the rate to one tenth, you must cut the starts to one hundredth.

## The product makes new wheels {#sec:oil-more-wheels}

So far one start stays one start, and the rate would be the same on each day. But the oil gets faster. Look at the product. In $\ce{ROOH}$ two oxygen atoms hold each other by a weak bond (@def:sul-peroxide-bond). It takes about 197 kJ/mol, where a C−H bond takes 400 (@sec:rad-two-bottles). At room temperature such a bond breaks now and then:
$$ \ce{RO-OH -> RO^. + ^.OH}. $$ {#eq:oil-peroxide-breaks}

::: figure fig:oil-peroxide-breaks {fig=e3-07-peroxide-breaks width=1}
A hydroperoxide breaks in the middle. Each oxygen atom keeps one electron. Both pieces are radicals, and both can take a hydrogen atom from an oil chain and start a wheel.
:::

One closed molecule has become two radicals. The first wheel makes hydroperoxides, some of them break, and there are more wheels, and these make more hydroperoxides. A reaction whose product makes it faster is called autocatalytic (@def:osc-autocatalysis). This is the thing of the last section that is small at the start and grows.

How long can this take in a kitchen? A group in the Netherlands kept rapeseed oil at 20 °C in closed vials, 1 mL of oil under 19 mL of air, in the dark [@boerkamp2025]. The oil had its own vitamin E, about 1 mmol in a kilogram. After 580 days the hydroperoxides began to grow faster than the model of the group had said. At that time there were about 113 mmol of them in a kilogram. The authors think that so many hydroperoxides gather in tiny clusters, where they meet each other more often. So the oil was far from fresh on day 580, and yet the worst was still to come.

::: pitfall pit:oil-what-is-used (The radical is not the fuel)
It is easy to think that the radicals are used up in the wheel like fuel. They are not. A turn gives the radical back. The fuel is $\ce{RH}$ and $\ce{O2}$. If you take away the oxygen, the wheel stands still at once. If you take away the radicals that are there now, the next start brings new ones, and the wheel goes on.
:::

## Where the smell comes from {#sec:oil-smell}

Hydroperoxides hardly smell. The smell comes one step later. When the radical $\ce{RO^.}$ of @eq:oil-peroxide-breaks sits in the middle of a chain, it can break the carbon chain beside it. The oxygen atom takes a C=O double bond, and the piece on one side comes off. Linoleic acid has 18 carbon atoms, and one of its hydroperoxides has the oxygen on carbon 13. If the chain breaks between carbon 12 and 13, the piece that comes off has the carbon atoms 13 to 18. That is an aldehyde with six carbon atoms, hexanal.

The small aldehydes fly easily, and a nose finds them in tiny amounts. In olive oil a study of 2026 sorts them by their size. Aldehydes with seven to nine carbon atoms go with the rancid smell. Some with five and six carbon atoms belong to the fresh, green smell of a new oil [@sordini2026]. So hexanal is no proof of an old oil by itself. In a nut or in crisps it is often used as a sign, and in olive oil it needs a second look.

Look back at the bottle of September. In May it already had hydroperoxides in it, and nobody noticed. The nose came last.

::: check chk:a-wheel-that-turns-itself
1. @fig:oil-check-round shows five particles at the wheel. Which of them are not used up when the wheel turns?
2. Write the sum of the two steps that repeat. Where have the radicals gone?
3. The starts become four times as many. How much faster does an oil without protection take up oxygen?
4. Why does one broken hydroperoxide give two new wheels, and not one?
:::

::: figure fig:oil-check-round {fig=e3-07-check-what-goes-round width=1}
For the check question 1. Five particles, A to E, at a wheel without names.
:::
