---
title: The thermal wavelength
---

You know how the states of an atom lie. Now add their Boltzmann factors, and you have $q$. There are $10^{29}$ of them. Nobody adds them one by one, and nobody has to.

## A sum becomes an area {#sec:mon-sum-area}

Take one direction first. With @eq:mon-one-level the sum is
$$ q_1 = \sum_{j=1}^{\infty}\mathrm{e}^{-aj^2}, \qquad a = \frac{h^2}{8mL^2kT}. $$ {#eq:mon-sum-one}

Draw each term as a bar with the width 1. Then the sum is the area of all bars. @fig:mon-sum-area shows the bars for three values of $a$, and over them the curve $\mathrm{e}^{-ax^2}$. For $a = 1$ the bars are coarse stairs. For $a = 0.01$ they fill the space under the curve so well that you hardly see a step. For argon in a box of 1 cm $a$ is $2\times10^{-18}$.

::: figure fig:mon-sum-area {fig=p6-04-sum-becomes-area width=1 interactive=sum-becomes-area}
The terms of the sum as bars, for $a$ = 1, 0.1 and 0.01. Over them the curve that belongs to them. The smaller $a$ is, the closer is the sum to the area. In the moving figure you choose $a$.
:::

The curve is one half of a bell. F1 found the area of a bell and promised a proof with "areas over a plane" (@der:are-gauss). You have the plane already. It is the squared paper of the last section.

::: derivation der:mon-bell (The area under half a bell) {lean="none: calculus over a quarter of a plane; the numbers after it test the result"}
1. Call the area $q_1$. Take an atom on a floor. The two directions are independent, so its sum is the product, $q_1\times q_1$ (@law:prt-product).
2. Now add the *same* states in another order: ring after ring. All states at the distance $r$ from the corner have the factor $\mathrm{e}^{-ar^2}$. Between $r$ and $r + \mathrm{d}r$ lies a quarter of a ring. It has the length $\tfrac12\pi r$ and the width $\mathrm{d}r$, so it holds $\tfrac12\pi r\,\mathrm{d}r$ states. Then
$$ q_1^2 = \int_0^\infty \mathrm{e}^{-ar^2}\;\tfrac12\pi r\,\mathrm{d}r. $$
3. This integral has a formula, thanks to the $r$. The slope of $-\mathrm{e}^{-ar^2}/(2a)$ is just $r\,\mathrm{e}^{-ar^2}$. From zero to the end it grows from $-1/(2a)$ to 0. So
$$ q_1^2 = \frac{\pi}{2}\times\frac{1}{2a} = \frac{\pi}{4a}. $$
4. Take the root:
$$ q_1 = \frac12\sqrt{\frac{\pi}{a}}. $$ {#eq:mon-bell}
:::

How far is the sum from the area? A program added the bars. For $a = 0.01$ the sum is 8.362 and the area is 8.862. For $a = 0.0001$ they are 88.12 and 88.62. The sum is always one half smaller. In a box of 1 cm $q_1$ is 625 million for argon. A half of a state more or less is of no importance there.

::: figure fig:mon-three-bells {fig=p6-04-bell-in-three-directions width=1}
Three directions, three sums. Each one is the area under a half bell, and the sum for the atom in the room is their product.
:::

## One length says it all {#sec:mon-wavelength}

Put $a$ into the result:
$$ q_1 = \frac12\sqrt{\frac{\pi\times8mL^2kT}{h^2}} = L\,\frac{\sqrt{2\pi mkT}}{h}. $$

Look at the form. On the left is a pure number, and on the right is $L$. So the rest must be one divided by a length.

::: definition def:mon-wavelength (The thermal wavelength) {lean="none: a definition, with nothing to prove"}
The **thermal wavelength** of a particle with the mass $m$ at the temperature $T$ is
$$ \Lambda = \frac{h}{\sqrt{2\pi mkT}}. $$ {#eq:mon-wavelength}
:::

Then $q_1 = L/\Lambda$. The number of open states in one direction says how often this length fits between the walls. For a room you multiply three directions, as in @fig:mon-three-bells.

::: law law:mon-q (The sum of a flying atom) {lean="none: the product of three areas, for a box that is much larger than the wavelength"}
A particle that flies freely in the volume $V$ has the **translational partition function**
$$ q = \frac{V}{\Lambda^3}. $$ {#eq:mon-q}
:::

So $q$ is the volume, counted in small cubes with the side $\Lambda$. In Chapter 1 we cut the room into cells, and we did not know their size. *Here it is.* The cell of a gas has the volume $\Lambda^3$, and nature chose it.

::: example ex:mon-argon-wavelength (Argon and helium)
For argon at $T = \qty{298.15}{K}$
$$ \Lambda = \frac{\qty{6.62607e-34}{J.s}}{\sqrt{2\pi\times\qty{6.6339e-26}{kg}\times\qty{1.380649e-23}{J/K}\times\qty{298.15}{K}}} = \qty{1.600e-11}{m}, $$
which is 16.0 pm. An atom of helium has a mass that is 9.98 times smaller. The root of 9.98 is 3.16, so helium has $3.16\times\qty{16.0}{pm} = \qty{50.5}{pm}$.

*Look back.* Two atoms of argon that touch have their centres 376 pm apart (@mod:sti-well). The wave of an argon atom is 20 times shorter than the atom is wide.
:::

What sort of wave is it? In P1 each moving thing got a wavelength, $h/(mv)$ (@law:orb-de-broglie). With the energy $\varepsilon = \tfrac12mv^2$ this is $h/\sqrt{2m\varepsilon}$. Compare it with $\Lambda$. The two are equal for an atom with the energy $\pi kT$. This is about twice the mean energy, $\tfrac32kT$. So $\Lambda$ is the wave of an atom that is rather fast for its temperature. The other atoms have waves of the same order.

::: figure fig:mon-wave-size {fig=p6-04-thermal-wavelength width=1}
Three lengths in a gas of argon at 25 °C and 1 bar. The wave has 16 pm, the atom has 376 pm, and the mean distance to the next atom is 3450 pm. The wave is drawn 50 times larger than the scale of the rest.
:::

::: figure fig:mon-heavier {fig=p6-04-heavier-more-states width=1}
Two atoms in one box, the right one with four times the mass. Its levels lie four times closer, so in one direction twice as many of them lie below $kT$.
:::

Two things make $\Lambda$ short: a large mass and a high temperature. @fig:mon-heavier shows why the mass does. A heavy atom has levels that lie closer, so there are more of them below the same energy. Remember this. It will turn an idea round that many people have.

::: figure fig:mon-table {fig=p6-04-wavelength-table width=1}
The thermal wavelength of six gases at 25 °C and at their boiling points, and the number of states for each atom at the boiling point and 1 atm. Computed from the masses; the boiling points from [@webbook2026].
:::

## How many states for each atom {#sec:mon-states-per-atom}

Now compare the two large numbers of the litre. It has $q = 2.44\times10^{29}$ open states and $N = 2.43\times10^{22}$ atoms. The quotient does not depend on the size of the vessel. With $V = NkT/p$ it is
$$ \frac{q}{N} = \frac{kT}{p\,\Lambda^3}. $$ {#eq:mon-states-per-atom}

::: example ex:mon-chairs (Ten million chairs)
For argon at 25 °C and 1 bar each atom has the room
$$ \frac{kT}{p} = \frac{\qty{4.1164e-21}{J}}{\qty{1.0e5}{Pa}} = \qty{4.116e-26}{m^3}. $$
This is a cube with a side of 3.45 nm. A small cube of the wavelength has $(\qty{1.600e-11}{m})^3 = \qty{4.093e-33}{m^3}$. So
$$ \frac{q}{N} = \frac{\qty{4.1164e-26}{m^3}}{\qty{4.0933e-33}{m^3}} = \qty{1.0056e7}{}. $$

*Look back.* Think of a hall with ten million chairs for each guest. The guests change their chairs all the time. When do two of them meet on one chair? Hardly ever. This is the reason why the next section can be short.
:::

::: figure fig:mon-chairs {fig=p6-04-states-for-each-atom width=1}
Ten million chairs and one guest. The large square has 100 × 100 fields. Each field stands for a thousand states of one atom. One of them is marked.
:::

::: check chk:mon-which-wavelength
@fig:mon-check-wavelength shows the thermal wavelengths of four gases without their names. The gases are hydrogen and helium at 25 °C, helium at 100 °C and krypton at 25 °C. Which bar belongs to which?
:::

::: figure fig:mon-check-wavelength {fig=p6-04-check-which-wavelength width=1}
Four thermal wavelengths in pm. Two of them belong to the same gas.
:::
