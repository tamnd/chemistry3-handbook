---
title: Light as a reagent
---

A photon leaves no salt behind. It needs no bottle, and nobody has to carry it out. Is light the perfect reagent?

It has one thing in common with all the others. It is counted in moles, and moles have a price.

## A mole of light {#sec:nrj-mole-of-light}

At 20 °C the thermal motion has about 2.4 kJ for each mole of molecules ($RT$). A photon of blue light, 450 nm, brings
$$ \frac{\qty{119627}{}}{450} = 266\ \text{kJ for a mole} $$
to a single place (@eq:lin-photon). That is a hundred times as much, and the liquid around it stays cool. *This* is what light can do and a wall cannot: put much energy into one molecule and leave its neighbours as they are.

::: figure fig:nrj-mole-of-light {fig=t3-06-mole-of-light width=1}
The energy of one mole of photons over the colours, computed. The short waves are the dear ones. The point is the lamp of @ex:nrj-lamp. The thermal motion at 20 °C would be a line of 2.4 kJ, too low to be seen here.
:::

Read the curve of @fig:nrj-mole-of-light as a price list. Red light of 700 nm costs 171 kJ for a mole, violet light of 400 nm costs 299. Whoever can do the job with red gets each photon for a little more than half.

But not each photon does the job. The [[quantum-yield>]] $\Phi$ counts the molecules of product for one photon that was taken in. A3 counted photons that came back in the same way (@def:glw-quantum-yield). Many molecules that have taken in a photon lose it again as heat, and nothing has happened.

::: example ex:nrj-lamp (The lamp behind one kilogram)
*The question.* A product has 150 g/mol. Its reaction needs one blue photon of 450 nm for each molecule, times the photons that are wasted. The lamp turns half of its current into light, and all of the light is taken in. How many kilowatt hours does one kilogram take, for $\Phi$ = 1, 0.1 and 0.01?

*Moles.* $1000/150 = 6.67$ mol of product.

*Light for* $\Phi = 1$. $6.67\times 266$ kJ = 1.77 MJ.

*Current.* Divide by 0.50: 3.54 MJ. One kilowatt hour is 3.6 MJ, so this is 0.98 kWh.

*The others.* At $\Phi = 0.1$ ten times as many photons: 9.8 kWh. At 0.01 a hundred times: 98 kWh.

*Look back.* At $\Phi = 1$ the light costs less than a sixth of the drying at 10 percent. At 0.01 it is 350 MJ, and it is the longest band of any account in this chapter. And nearly all of it becomes heat in the vessel, so somebody pays a second time, for the cooling.
:::

::: figure fig:nrj-lamp-account {fig=t3-06-lamp-account width=1}
Kilowatt hours for one kilogram against the quantum yield, computed for three efficiencies of the lamp. Both axes go in steps of ten, and so the law is a straight line.
:::

The law of @fig:nrj-lamp-account in symbols, with the efficiency $\eta$ of the lamp, the wavelength $\lambda$ in nanometres and the molar mass $M$ in g/mol:
$$ W = \frac{\qty{119627}{}}{\lambda\,\Phi\,\eta\,M}\ \text{MJ for one kilogram.} $$ {#eq:nrj-lamp}

There is a good surprise too. If the photon only starts a chain, one of them makes ten or a hundred molecules, and $\Phi$ is larger than 1. Then the light on the bill is nearly nothing. So "a photon route" can be the cheapest or the dearest of all. The word does not say which, and $\Phi$ does.

## How deep does the light go? {#sec:nrj-how-deep}

In a flask in a drawing the light is everywhere. In a real vessel it is not.

A solution that takes in light well takes it in *soon*. Each layer swallows the same share of what reaches it (@sec:bee-law). Let the first centimetre take 90 percent. Then the second takes 90 percent of the rest, and after it only 1 percent is left.

::: figure fig:nrj-how-deep-light-goes {fig=t3-06-how-deep-light-goes width=1}
Light that is left at each depth, computed for a solution that takes in 90 percent in each centimetre. Left a tube of 1 cm, right a vessel of 10 cm. The grey part of the vessel is dark.
:::

In the vessel of 10 cm, eight tenths of the liquid stand in the dark (@fig:nrj-how-deep-light-goes). They are warmed, stirred, and do nothing. A larger pot makes it worse: its volume grows faster than the wall through which the light comes in. This is why a photon route that shines in a tube on the bench does not grow by taking a larger flask. It grows by *more* thin tubes, by pumping the liquid through them, or by a lamp that sits inside.

So a designer of such a vessel has two wishes that pull against each other. A thin layer lets light escape at the back. A thick layer has a dark part. In @exr:nrj-best-width you find the best thickness.

What does light save, then? It can save a hot vessel, a reagent that leaves a salt, or a whole step. Chapter 3 counts these. What it does not save by itself is the water behind the reaction. The kilogram still has to be dried.

::: figure fig:nrj-check-colour-or-yield {fig=t3-06-check-colour-or-yield width=1}
For question 2. Kilowatt hours for one kilogram: today, and with two improvements that somebody offers. The bars are to scale and without numbers.
:::

::: check chk:light-as-a-reagent
1. A mole of photons of 600 nm: how many kilojoules? Can it do the job of @ex:nrj-lamp, if the molecule takes in blue light only?
2. In @fig:nrj-check-colour-or-yield one seller offers a lamp with 70 instead of 50 percent. A chemist offers a quantum yield of 0.2 instead of 0.1. Which bar belongs to whom?
3. A solution takes in 50 percent of the light in each centimetre. How much is left after 4 cm? Is this vessel too thin or too thick?
:::
