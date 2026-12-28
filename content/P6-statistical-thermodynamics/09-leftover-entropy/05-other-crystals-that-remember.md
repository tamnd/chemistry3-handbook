---
title: Other crystals that remember
---

Other solids do what ice does. A crystal keeps entropy when it had many ways and then lost the time to choose one.

## A molecule with two ends {#sec:lef-two-ends}

Carbon monoxide is a poisonous gas, and here we need only its crystal far below zero. The molecule is a short rod with two ends that are nearly alike (@sec:low-co). In its crystal each molecule lies as CO or as OC.

::: figure fig:lef-co {fig=p6-09-co-lies-either-way width=1}
A layer of solid carbon monoxide, drawn flat. About a quarter of the molecules, chosen by random numbers, lie the other way round.
:::

::: law law:lef-two-ends (Two ways to lie) {lean="none: the ways of a crowd with two shares, from Chapter 1"}
In a crystal of $N$ marked places, let the share $x$ of the molecules lie one way and the rest the other way, with no pattern. The leftover entropy is
$$ S_0 = -Nk\left[x\ln x + (1-x)\ln(1-x)\right]. $$ {#eq:lef-two-ends}
It is largest for $x = \tfrac12$, and then it is $R\ln2 = \qty{5.76}{J/(K mol)}$ for one mole.
:::

This is @eq:thr-shares again. Two conditions belong to it. The molecules must lie at random, and each place must be marked. A place in a crystal needs no label, because it does not move.

::: example ex:lef-carbon-monoxide (What 4.6 tells)
For carbon monoxide the heats give 4.6 J/(K mol) less than the spectrum [@kozliak2008].

*How many ways?* $\mathrm{e}^{4.6/8.3145} = 1.74$ for each molecule, and not 2.

*Which share?* @eq:lef-two-ends gives 4.68 for $x = 0.25$ and 4.58 for $x = 0.24$. So about a quarter lies the wrong way.

*What does the wrong way cost?* Suppose that the molecules keep the Boltzmann factor down to some temperature, and then stop. At this moment there were three right ones for each wrong one, so $\mathrm{e}^{-\varepsilon/(kT)} = \tfrac13$ and $\varepsilon = kT\ln3$. The crystal melts at 68 K [@linstrom2026], so they stopped below this. For one mole the price is at most
$$ RT\ln3 = \qty{8.3145}{J/(K mol)}\times\qty{68}{K}\times\qty{1.0986}{} = \qty{621}{J/mol}. $$

*Look back.* This is a small price. On a warm day $RT$ is four times as large. At 10 K the same price would leave less than one wrong molecule in a thousand, *if* the molecules could still turn.
:::

::: figure fig:lef-small-price {fig=p6-09-small-price-long-wait width=1}
Two ways to lie, with a small difference in energy and a high hill between them. Left: warm, and the molecules go to and fro. Right: cold. The lower way would win, but no molecule gets over the hill.
:::

So two things belong to a crystal that remembers: a *small price* and a *high hill* (@fig:lef-small-price). If the price is large, the crystal finds its order while it is still warm. Hydrogen chloride does this at 98 K [@rao1972]. If the hill is low, it finds its order in the cold.

## Mixed crystals and glasses {#sec:lef-mixed}

Take a salt in which a part of the chloride ions is replaced by bromide ions. The net is the same, and on each place for a halide ion sits one kind or the other. If they sit at random, @eq:lef-two-ends holds, and $x$ is now the share of the bromide. With one bromide ion for three chloride ions it gives 4.68 J/(K mol), as for carbon monoxide.

::: figure fig:lef-mixed {fig=p6-09-mixed-crystal width=1}
A layer of a mixed crystal, drawn flat. The large circles are chloride and bromide ions on places of one kind. The bromide ions were set by random numbers. The net is perfect, and the filling is one way of a huge number.
:::

The same holds for isotopes. Ordinary chlorine has two kinds of nuclei, and they sit at random in each crystal of a chloride. This mixing gives entropy, too. But no reaction parts the isotopes, so this entropy is on both sides of each account and drops out. The tables leave it away. *A table of entropies says which ways it counts, and which ones it leaves out.*

A glass goes one step further. It has no net at all (@fig:lef-glass). It is a liquid that had no time, and it keeps a part of the ways that the liquid had (@sec:low-glass). We cannot count these ways on paper, because there is no net to count on.

::: figure fig:lef-glass {fig=p6-09-glass-and-crystal width=1}
The same particles as a crystal and as a glass, drawn flat. In the crystal each place is known. In the glass the places themselves are one way of many.
:::

## How long is frozen? {#sec:lef-frozen}

"Frozen" sounds like "for ever". It is a statement about a clock. In 2017 a group in Montana published how long the molecules of pure ice need to turn round [@buckingham2017]. At 145 K they need less than one second. At 120 K it is 42 seconds, and at 102 K it is 4000 seconds. A single measurement at 102 K took them 20 hours.

::: figure fig:lef-frozen-or-rest {fig=p6-09-frozen-or-at-rest width=1}
The time that the molecules of ice need to turn round, against the temperature. Dots: measured, eight of the points of [@buckingham2017] for one direction in the crystal. Line: the same rule continued into the cold, which nobody has measured.
:::

::: example ex:lef-how-long (Twenty years at 72 K)
The points of @fig:lef-frozen-or-rest follow a Boltzmann factor with a hill of 0.256 eV, or 24.7 kJ/mol [@buckingham2017]. From 102 K down to 72 K the time grows by
$$ \exp\left[\frac{\qty{24700}{J/mol}}{\qty{8.3145}{J/(K mol)}}\left(\frac{1}{\qty{72}{K}} - \frac{1}{\qty{102}{K}}\right)\right] = \mathrm{e}^{\qty{12.1}{}} = \qty{1.9}{}\times10^5. $$
So 4000 s become $7\times10^8$ s, or some twenty years. At 50 K it would be two billion years.

*Look back.* This is the rule of the warm ice continued far into the cold, and there it may fail. But the size speaks for itself. A laboratory cools its ice within days. Somewhere near 100 K the molecules lose the race, and the crystal keeps the way that it had.
:::

## A crystal that gets help {#sec:lef-help}

Is the ice in the freezer stuck? No. At 255 K the rule of @ex:lef-how-long gives
$$ \qty{4000}{s}\times\exp\left[\qty{2970}{K}\left(\frac{1}{\qty{255}{K}} - \frac{1}{\qty{102}{K}}\right)\right] \approx \qty{0.0001}{s} $$
for one turn, with $\varepsilon/k = 2970$ K for the hill of 0.256 eV. Each molecule turns thousands of times in a second, and the crystal runs through its ways. This disorder is not a fault of the ice. Above 72 K it *is* the state of rest.

Below 72 K an ordered ice would be the state of rest, but there pure ice has no time to find it. A crystal can get help. If the water has a trace of potassium hydroxide in it, the hydrogen atoms move much more easily. Such a crystal finds its order when it is kept in the cold. When it gets warm again, its heat capacity has a sharp peak at 72 K, and there the order breaks [@kozliak2008]. The ordered form is called ice XI.

::: figure fig:lef-trace {fig=p6-09-helped-by-a-trace width=1}
Pure ice and ice with a trace of potassium hydroxide, both kept near 60 K. The trace makes a fault in the net. The fault can walk, and each line that it passes changes its arrow. Drawn flat and not to scale.
:::

How does it work? The hydroxide ion is a molecule with one hydrogen atom too few. It makes a fault in the net, and a fault is a door (@sec:lef-faults). A neighbour turns its arrow, and the fault is now one place further. Step by step it walks through the crystal, and behind it the arrows have changed. The hydroxide is not used up. *It is a catalyst for the order of a crystal.*

## What the third law promises {#sec:lef-third-law}

::: law law:lef-third-law (The third law, in ways) {lean="none: a statement about nature, with the ways of Chapter 1"}
Near 0 K the entropy of a sample goes to
$$ S_0 = k\ln W_0, $$ {#eq:lef-third-law}
where $W_0$ is the number of ways among which the sample can no longer change. It is zero when only one way is left. A crystal that can always find the way with the lowest energy, and has only one, ends at zero.
:::

::: figure fig:lef-third-law {fig=p6-09-what-the-third-law-says width=1}
Two crystals on the way to 0 K. The upper one follows and ends with one way. The lower one stops, and keeps the logarithm of its ways.
:::

This does not break the third law of P3 (@law:low-third-law). That law speaks of a perfect crystal, and here you see what "perfect" asks for: not a clear and well-formed crystal, but *one way*. An ice cube is a well-formed crystal with $1.5^N$ ways.

You may object. A crystal of ice at 10 K lies in *one* of its ways and not in all of them. So why is its entropy not zero?

Begin in the freezer. At 255 K the crystal runs through its ways, and nobody doubts that all of them count. Now cool it. Near 100 K the turning stops. But at this stop no heat goes out, and an account that follows the heat sees no loss of ways. So they are still in the entropy at 0 K.

You can say the same without heat. The entropy counts what you do not know. The recipe "cool the ice" does not say in which way it stops. Ten thousand cubes that were cooled alike have stopped in ten thousand ways. The steam that you make from them has lost all trace of this. So an account that wants to end at the steam must count all of them.

::: figure fig:lef-which-remember {fig=p6-09-which-crystals-remember width=1}
Eight solids and what they keep near 0 K. Measured values from [@kozliak2008; @feistel2006]. Laughing gas has 6, and two ways cannot give more than 5.76. The difference is the doubt of the measurement. For the three with a zero the text or P3 gives the reason.
:::
