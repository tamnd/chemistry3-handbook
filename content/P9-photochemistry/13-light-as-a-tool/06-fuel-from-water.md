---
title: Fuel from Water
---

Water does not fall apart in the sun. A lake in summer gives no hydrogen. And yet there is a white powder in Japan that lies under water in the sun, and bubbles rise from it. *What does the powder do that the lake cannot?*

## What water asks {#sec:lgt-ask}

The reaction is

$$ \ce{H2O(l) -> H2(g) + 1/2 O2(g)} \qquad \Delta G^\circ = +237.1\ \mathrm{kJ/mol} $$ {#eq:lgt-split}

It goes uphill. For each molecule of hydrogen two electrons move, so for one electron the price is
$$ \frac{237.13\ \mathrm{kJ/mol}}{2 \times 96.485\ \mathrm{kC/mol}} = 1.23\ \mathrm V . $$

A photon that pays for one electron must bring 1.23 eV or more. This is light of 1,009 nm or shorter. All of the visible light would do, and even some infrared. So why does the lake lie still? For two reasons. Water has no colour, so it does not take the light (@law:mea-only-absorbed-light). And one photon moves one electron, but four electrons must leave two molecules of water before one molecule of oxygen is born. Somebody has to take the photons, hold the charges apart, and collect them.

::: figure fig:lgt-water-asks {fig=p9-13-water-asks-for-1-23-volts width=1}
What a photon brings, and what the splitting of water needs. The price is 1.23 eV. In practice one needs 1.6 to 2.4 eV. A green photon has enough. Strontium titanate has a gap of 3.25 eV and takes only what lies above it.
:::

A powder of a semiconductor does it. A photon with more than the band gap lifts an electron, and a hole stays behind. The electron goes to one place on the grain and makes hydrogen. The hole goes to another place and makes oxygen. In practice 1.23 eV are not enough. Some energy must push the charges apart, and both reactions need a push. With this one needs about 1.6 to 2.4 eV [@wikipediawatersplitting2026].

::: definition def:lgt-solar-fuel (Solar fuel) {lean="none: a definition, with nothing to prove"}
A **solar fuel** is a substance that has been made with the energy of sunlight and gives this energy back when it burns. Hydrogen from water is the simplest one.
:::

One of the best studied powders is strontium titanate, $\ce{SrTiO3}$, with a little aluminium in it. Its gap is 3.25 eV [@wikipediastrontiumtitanate2026]. So it takes light below about 381 nm, which is ultraviolet. It is white, and for this work white is a bad colour.

## A field of panels {#sec:lgt-field}

In 2021 Hiroshi Nishiyama and his colleagues reported on a field of flat panels with this kind of powder, 100 m² in all [@nishiyama2021]. It stood in the open for several months. Water ran in, a mixture of hydrogen and oxygen came out, and a thin skin of plastic let the hydrogen through. The best value was 0.76 percent. What is this a percent *of*?

::: figure fig:lgt-field {fig=p9-13-field-of-panels width=1}
A field of 100 m² in full sun. 100 kW of light fall on it, and 760 W go into hydrogen. In one hour this is 23 g. A drawing.
:::

Say it in words first. It is the share of the sunlight that is kept in the hydrogen. What comes in is the power of the light on each square metre $P$, times the area $A$, times the time $t$. What is kept is the amount of hydrogen times the free energy that it can give back:

$$ \eta_\mathrm{STH} = \frac{n_{\ce{H2}}\,\Delta G^\circ}{P A t} $$ {#eq:lgt-sth}

STH stands for *solar to hydrogen*.

::: example ex:lgt-panel (An hour of sun on 100 square metres)
*The question.* The field has 100 m², the sun brings 1000 W to each square metre, and the share is 0.76 percent. How much hydrogen comes in an hour?

*Guess first.* A bucket of gas, a room full, a truck full?

*Work.* The light brings $1000 \times 100 = 10^{5}$ W. Of this $0.0076 \times 10^{5} = 760$ W are kept. Each mole of hydrogen holds 237.13 kJ:
$$ \frac{760\ \mathrm{J/s}}{237{,}130\ \mathrm{J/mol}} = 3.2 \times 10^{-3}\ \mathrm{mol/s} $$
In 3600 s this gives 11.5 mol, or $11.5 \times 2.016 = 23$ g.

*Look back.* 23 g sound like little, but as a gas at 25 °C this is almost 290 litres, a full bathtub and a half. The same field with solar cells and a good apparatus for splitting water would give many times more. In the laboratory the best such pair keeps 30 percent [@nishiyama2021].
:::

The authors are honest about it. They write that the making of hydrogen is inefficient, and that the whole system costs more energy than it gives [@nishiyama2021]. What they wanted to show was something else: that such a field can run for months, and that one can handle the gas. For hydrogen and oxygen together explode at a spark. Nobody should make this mixture at home, not even a little of it.

## Two numbers, both true {#sec:lgt-two-shares}

A year before, a group with some of the same people had written about the same kind of powder. They found that up to 96 percent of the photons do their work [@takata2020]. 96 percent, and 0.76 percent. Is one of them wrong?

::: example ex:lgt-two-shares (Ninety-six and zero point seven six)
*The question.* Which question does each of the two numbers answer?

*Work.* Ask of each share: a part of what, and at which colour?

The 96 percent are a part of the *photons* that fell on the powder, *between 350 and 360 nm* [@takata2020]. Each of them moved one electron to where it was needed. This is a quantum yield, here counted on the light that arrives.

The 0.76 percent are a part of the *energy* of *all the sunlight* that fell on the panel.

Now go from one to the other. In sunlight the light below 380 nm brings 0.095 mmol of photons to each square metre in a second (`data/P9/sun-for-water`). Two of them make one molecule of hydrogen. If all of them worked, this would keep
$$ \tfrac12 \times 0.095 \times 10^{-3}\ \mathrm{mol/s} \times 237{,}130\ \mathrm{J/mol} = 11\ \mathrm W $$
of the 1000 W, or 1.1 percent.

*Look back.* So with this powder nobody can ever keep more than about 1.1 percent. The field had 0.76. It reached two thirds of what is possible. Both numbers are true, and both are good. The trouble is not the yield. The trouble is the colour.
:::

::: figure fig:lgt-two-shares {fig=p9-13-two-shares-side-by-side width=1 interactive=two-shares-side-by-side}
Two shares for one gap. Dashed: the share of the photons with enough energy that work, set to 100 percent. Solid: the share of the energy of sunlight that hydrogen can keep at best. Filled dot: the field of panels. The farther the gap goes to the red, the more sunlight counts. Computed from the standard spectrum [@pvlibspectrum2026].
:::

@fig:lgt-two-shares shows the way out. A powder that takes light up to 500 nm could keep 7.9 percent, and one that goes to 600 nm 16 percent. That is why people look for powders with a colour. But then each photon brings less, and at the same time it must still pay 1.23 V and the push. So far the yields of the coloured powders are smaller. *A photon that is not taken pays nothing, and a photon that is too small pays nothing either.*

::: figure fig:lgt-check-number {fig=p9-13-check-which-number width=1}
For @chk:lgt-number. Four headlines, all invented.
:::

::: check chk:lgt-number
Read the four headlines in @fig:lgt-check-number.

1. For which of them can you say how much hydrogen a roof would give?
2. Which one leaves out the colour of the light?
3. Which one cannot be true?
4. What would you ask the writer of the second headline?
:::

*Who takes the photon?* A grain of a powder. *The first step?* An electron and a hole. *What makes it large?* Nothing. One photon, one electron, two photons for a molecule of hydrogen. A fuel must hold the energy, so there can be no gain. In a film the bath pays for the gain, in a chip the acid does it. Here the photons themselves *are* the goods. In @sec:gma-leaf-beside-panel a leaf stands beside this panel, and you will see that the leaf has the same trouble and another answer.
