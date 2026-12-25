---
title: Deep electrons
---

## A larger coin {#sec:pes-larger-coin}

The helium lamp pays 21 eV. The two innermost electrons of a carbon atom cost nearly 300 eV. For them you need another coin, an X-ray photon. A tube with aluminium in it gives photons of 1487.0 eV. Machines like this stand in many laboratories, behind walls that stop the rays.

::: figure fig:pes-lamp-and-x-ray {fig=p5-11-lamp-and-x-ray width=1}
Two photons, two depths. The helium lamp asks the outer electrons, which make the bonds. The X-ray photon reaches the electrons near the nucleus too.
:::

::: figure fig:pes-deep-elements {fig=p5-11-deep-electrons-of-elements width=1}
What the innermost electrons of six elements cost [@williams2000]. The values of nitrogen, oxygen, fluorine and neon belong to the gases and count from the free electron. Those of boron and carbon belong to solids and count from another zero, which lies some electronvolts away.
:::

From one element to the next the price grows by 100 eV and more. No bond can do that: bonds change these prices by a few electronvolts. So a line of this kind says at once which element it comes from. P1 used the same prices to build the shells (P1, @sec:per-the-rest-tells).

::: example ex:pes-two-elements (A gas with two deep lines)
X-ray photons of 1487.0 eV fall into a gas. Two strong lines have electrons with 1077 and 944 eV. The numbers of the gas are invented. Which elements are in it? And which gas is it?

*Estimate.* The prices are about 400 and about 550 eV. In @fig:pes-deep-elements two elements lie there.

*Solution.* $1487 - 1077 = 410$ eV, and $1487 - 944 = 543$ eV. These are nitrogen and oxygen.

*Check.* Carbon would stand near 290 eV, with electrons of 1200 eV. There is no such line, so there is no carbon.

*Which gas?* The two places do not tell. It can be air, or one of the compounds of nitrogen with oxygen. For more you need the strengths of the lines, their exact places, or another instrument.
:::

## The neighbours move the line {#sec:pes-neighbours}

A deep electron takes no part in a bond. It sits near its own nucleus and hears of the neighbours only from far away. Does it hear of them at all?

::: figure fig:pes-neighbours {fig=p5-11-neighbours-move-the-line width=1}
Four carbon atoms in one molecule, ethyl trifluoroacetate. The prices of their innermost electrons are measured [@mejiarodriguez2021]. The width of the lines and their equal heights are drawn.
:::

It does. The molecule in @fig:pes-neighbours has four carbon atoms with four kinds of neighbours. The atom with three hydrogen atoms has 291.5 eV. The one with one oxygen atom has 293.2 eV, and the one with two oxygen atoms and a double bond has 295.8 eV. The one with three fluorine atoms has 298.9 eV.

Why? Fluorine and oxygen pull the outer electrons of the carbon atom toward themselves. A cloud with fewer electrons shields the nucleus less, also for the electrons inside. So the deep ones are held a little more firmly. *The more the neighbours pull, the higher the price.* The whole range is 7 eV, against 280 eV that carbon costs in any case.

Kai Siegbahn and his group in Uppsala saw this from 1957 on and made a method of it. They called it ESCA, electron spectroscopy for chemical analysis, and he got one half of the Nobel Prize in Physics in 1981 [@wikipediasiegbahn2026]. Today the method tells what covers the outermost layers of a solid, because electrons from deeper down do not get out with their full energy.

## Price and level {#sec:pes-price-and-level}

We have used the names of orbitals for the bands. Is a band an orbital?

::: law law:pes-minus-the-level (The price is about minus the level) {evidence=lab:pes-steps-of-the-ion lean="none: recalled from law:scf-koopmans, with its limits"}
For a molecule with full pairs of electrons, the vertical ionization energy is about minus the energy of the orbital from which the electron leaves:
$$ E_\mathrm{vertical} \approx -\varepsilon. $$ {#eq:pes-minus-the-level}
The error is often 0.5 to 1.5 eV for the outer electrons and tens of electronvolts for the deepest ones. The order of two levels that lie closer together than this error can come out wrong.
:::

This is @law:scf-koopmans of Q1, read from the other side. The left side is measured. The right side comes from a model in which each electron moves in the mean field of the others.

::: figure fig:pes-level-against-price {fig=p5-11-level-against-price width=1}
Water: minus the computed level against the measured price [@marie2024]. The levels are those of Q1. On the line both would be equal. All four points lie above it.
:::

Why do all four levels ask too much? The model takes one electron out and holds all others where they were. The true electrons do not wait. One push is gone, so they move closer to the hole. This sets energy free, and the photon has to pay less.

::: figure fig:pes-rearranges {fig=p5-11-what-is-left-rearranges width=1}
What the model leaves out. Left: all electrons before. Middle: one is gone, and the others stay, as the model has it. Right: the others have moved closer, and the ion lies lower. The clouds are sketches.
:::

For the deepest electrons this counts most. In neon the level asks 892 eV, and the measured price is 870 eV. The nine others need the time of the leaving electron to close up, and they save 22 eV.

There is a second limit. At 32.4 eV in water one finds not one clean band but other signals around it (Q1, @exr:scf-prices-of-water). While one electron leaves, a second one can be lifted. Then "one orbital, one band" ends. So the rule is good for the outer electrons, and it gets worse with depth.

## What was measured? {#sec:pes-what-was-measured}

Write down what the instrument gives you: a list of energies of motion and a count for each. From these you get differences between *two states of a whole system*, the molecule before and the ion after. An orbital is a function in a model that helps to sort them. It has no scale and no counter in the machine.

This is no weakness. The name $\pi$ told you that the row would be long, and it was long. A name that forecasts well is worth keeping. But the forecast is what was tested, and the orbital itself was not seen.

::: check chk:pes-what-was-measured
@fig:pes-check-measured has five sentences from an invented laboratory report. Two of them claim more than the machine can give. Which ones?
:::

::: figure fig:pes-check-measured {fig=p5-11-check-what-was-measured width=1}
For @chk:pes-what-was-measured. Five sentences about one spectrum of nitrogen.
:::

::: answer chk:pes-what-was-measured
Sentences 2 and 5. In sentence 2 the $\sigma$ orbital was "seen". Electrons were counted, and the orbital was used to name the band. In sentence 5 there are "no deeper electrons", but the photon had only 21.22 eV, and what costs more stays silent. The three others are a price, a difference of two lines, and an ion whose vibration was read from these lines.
:::

Now you know the way from the coin to the job, and you know where it ends. The next two pages are for your own hands: thirty electrons on cards, and the ion of nitrogen from a table.
