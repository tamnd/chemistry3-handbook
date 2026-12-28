---
title: The Price of Oxygen
---

## There is no gas in a stone {#sec:rbd-no-gas}

Nearly half of the mass of the rocks at the surface is oxygen, 46.6 percent [@hem1985]. Yet you find no bubble of $\ce{O2}$ in them. The oxygen is there as oxide ions, held by silicon, aluminium, iron and other metals. A stone holds much oxygen and has none to breathe.

Still, geologists say of a lava that it had an oxygen pressure of $10^{-11}$ bar. Which pressure is that? At 1000 °C it would be 57 million molecules in a cubic centimetre. Nobody has pumped such a gas out of a lava. In the melt there is no gas of this kind at all.

You know the answer from copper and its oxide (@sec:ext-oxide). The number is a price. Something in the lava takes up oxygen until it costs as much as in a gas of $10^{-11}$ bar. What it says is *how firmly the oxygen is held*.

::: definition def:rbd-oxygen-fugacity (Oxygen fugacity) {lean="none: a definition, with nothing to prove"}
The **oxygen fugacity** $f_{\ce{O2}}$ of a rock, a melt or a water is the fugacity (@def:fug-fugacity) of a gas of oxygen that would be in balance with it. The gas need not be there.
:::

A low number means that oxygen is dear: to take it out costs much energy. We give the number in bar and nearly always as its logarithm.

::: figure fig:rbd-pump {fig=e4-10-a-pressure-nobody-pumps width=1}
On the left a pump on a hot melt: it finds nothing. On the right the same number as a price. The lower the fugacity, the more energy one mole of $\ce{O2}$ costs.
:::

## Two minerals hold the price {#sec:rbd-two-hold}

Put ice into a glass of water. As long as there is ice *and* water, the glass stays at 0 °C. Bring a little heat, and some ice melts. Take a little away, and some water freezes. The pair holds the temperature.

Two minerals can do the same with oxygen. Take magnetite, $\ce{Fe3O4}$, and hematite, $\ce{Fe2O3}$. Bring a little oxygen, and some magnetite turns to hematite:
$$ \ce{4Fe3O4(s) + O2(g) <=> 6Fe2O3(s)}. $$
Take oxygen away, and some hematite turns back. While both are there, the price does not move.

::: figure fig:rbd-two-minerals {fig=e4-10-two-minerals-hold-the-price width=1}
Magnetite is a store with free room for oxygen, hematite is the full store. As long as both are there, oxygen that comes in goes from one to the other, and its price stays. When one is used up, the price is free to move.
:::

::: definition def:rbd-mineral-buffer (Mineral buffer) {lean="none: a definition, with nothing to prove"}
A **mineral buffer** is a set of minerals that take part in one reaction with oxygen. While all of them are there, they fix the oxygen fugacity at each temperature.
:::

Laboratories use such mixtures on purpose. A powder of nickel and nickel oxide beside a sample keeps the sample at one oxygen fugacity through a long experiment, and nobody has to turn a tap [@wikipediamineralbuffer2026].

What is the price? Write the reaction for *one* mole of $\ce{O2}$. All solids are pure and count as 1 (@sec:ext-solids), so only the gas is left in the constant: $K = p^\circ / f_{\ce{O2}}$ with $p^\circ = \qty{1}{bar}$. With $\Delta G^\circ = -RT \ln K$ (@eq:ext-rule) this gives
$$ \log\,(f_{\ce{O2}}/p^\circ) = \frac{\Delta G^\circ}{\qty{2.303}{}\,RT}. $$ {#eq:rbd-buffer}
The amounts of the minerals do not stand in it. One grain of each is enough, as one piece of ice is enough for 0 °C.

## Four pairs {#sec:rbd-four-pairs}

Four buffers are used again and again. In each the iron or the nickel goes up by one step.

::: example ex:rbd-four-pairs (Four prices from printed energies)
What do four buffers fix at 1000 °C and at 1200 °C?

*The equations*, each for one mole of $\ce{O2}$. Fayalite, $\ce{Fe2SiO4}$, is olivine with only iron in it. Wüstite is iron oxide with a few empty places for iron, and the table has it as $\ce{Fe_{0.947}O}$.

| pair | reaction for one mole of $\ce{O2}$ |
| --- | --- |
| hematite, magnetite | $\ce{4Fe3O4 + O2 -> 6Fe2O3}$ |
| nickel oxide, nickel | $\ce{2Ni + O2 -> 2NiO}$ |
| quartz, fayalite, magnetite | $\ce{3Fe2SiO4 + O2 -> 2Fe3O4 + 3SiO2}$ |
| wüstite, iron | $\ce{1.894Fe + O2 -> 2Fe_{0.947}O}$ |

<!-- chb:allow N007 the energy is a line between two columns of the table for high temperatures, and thermo/usgs.yaml holds 25 °C -->
*One of them in full.* The table gives the Gibbs energy of formation of $\ce{NiO}$ as −132.4 kJ/mol at 1200 K and as −124.0 at 1300 K [@robie1995]. At 1000 °C, which is 1273 K, it is −126.3 by a straight line between the two. Two moles form, so $\Delta G^\circ = \qty{-252.5}{kJ}$ for one mole of $\ce{O2}$. The denominator $2.303\,RT$ is 24.37 kJ/mol at this temperature. So the logarithm is $-252.5/24.37 = -10.4$.

*All four.*

| buffer | $\Delta G^\circ$ at 1000 °C (kJ) | log $f$ at 1000 °C | $\Delta G^\circ$ at 1200 °C (kJ) | log $f$ at 1200 °C |
|:--|--:|--:|--:|--:|
| hematite, magnetite | −136.5 | −5.6 | −79.0 | −2.8 |
| nickel oxide, nickel | −252.5 | −10.4 | −219.3 | −7.8 |
| quartz, fayalite, magnetite | −269.0 | −11.0 | −234.8 | −8.3 |
| wüstite, iron | −362.1 | −14.9 | −336.1 | −11.9 |

Table: Four buffers, computed from [@robie1995]. $f$ in bar, $\Delta G^\circ$ for one mole of $\ce{O2}$.
:::

Hematite holds its oxygen loosely, so it can be had for 137 kJ. Iron in contact with wüstite has a grip more than twice as strong. Between the two extremes there are nine powers of ten.

::: figure fig:rbd-ladder {fig=e4-10-ladder-of-buffers width=1 interactive=ladder-of-buffers}
Four buffers from 700 to 1200 °C, computed from [@robie1995]. All climb with the temperature, and they do so nearly side by side.
:::

A ladder also tells you which minerals can live together. A mineral that belongs high up, such as hematite, gives oxygen to one that belongs low down, such as iron metal. The two react until one is gone. Minerals can stay side by side for long only if there is a price at which all of them last.

## Not the height but the distance {#sec:rbd-distance}

Look at the lines. Near 1000 °C each buffer falls by 0.15 to 0.17 in the logarithm when it cools by 10 °C, and *nothing has been oxidized or reduced* in it. So the bare number $10^{-11}$ bar says little. You must know the temperature too.

But all lines fall together, and the distance between two of them hardly changes. From the line of quartz, fayalite and magnetite up to the line of nickel it is 0.68 at 1000 °C and 0.56 at 1200 °C. That gives a better question. Not "how high?", but *how far above or below a known buffer?* Most people measure from quartz, fayalite and magnetite, and write FMQ or QFM for it.

::: figure fig:rbd-distance {fig=e4-10-distance-from-the-pair width=1}
Places of melts and of the mantle, as powers of ten above or below the buffer of quartz, fayalite and magnetite. Iron and hematite are the two buffers at 1200 °C from @ex:rbd-four-pairs. The value for the time of the core and the one for the mantle are from [@aulbach2019], the range for lavas above sinking plates from [@hu2024].
:::

What do the distances say?

- When the core of the Earth formed, metal and rock were together. The upper mantle then was about 4.5 powers of ten *below* the buffer [@aulbach2019]. That is where iron metal can last.
- The upper mantle of today lies close to the buffer. When it got there is an open question, as the same paper says.
- Lavas from volcanoes above a sinking plate lie one to two powers of ten *above* it [@hu2024]. Hematite is still far away. The sinking plate brings something along that takes electrons.

How can anyone read that from a stone? The melt has cooled long ago. But some drops of it were shut into growing olivine crystals. In such a glass drop one can measure how much of the iron has the charge 3+ and in which form the sulfur is [@hu2024]. There are other ways, and they do not always agree.

::: check chk:rbd-which-pair
@fig:rbd-check-which-pair lists five sets of minerals. They are kept at 1000 °C for a long time. Which can stay together, and which will react? For each that reacts, say who takes the oxygen.
:::

::: figure fig:rbd-check-which-pair {fig=e4-10-check-which-pair width=1}
For the check above. Five sets of minerals at 1000 °C.
:::
