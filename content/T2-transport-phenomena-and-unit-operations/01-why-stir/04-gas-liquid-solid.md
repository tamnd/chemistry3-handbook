---
title: Gas, liquid, solid
---

Everything about a walker sits in $\ell^2/t_1$. So look at one step in a gas, in a liquid and in a solid. Then you can guess $D$ without a table.

## In space there are three coins {#sec:stw-three-coins}

A molecule walks in three directions and not along a line. If its steps point anywhere, only a third of each squared step belongs to the direction that you care for. So in space
$$ D = \frac{\langle\ell^2\rangle}{6t_1} , $$ {#eq:stw-d-in-space}
with the mean square of a step on top. The clock and Fick's law stay as they are. @exr:stw-two-and-three-dimensions asks you to show it.

## In a gas: long flights {#sec:stw-gas}

A gas is nearly empty. A molecule flies straight, hits another one, and flies off in a new direction. The step is the free path $\lambda$, and the time of a step is $\lambda$ divided by the mean speed $\bar v$. The flights have different lengths, some short and a few long, and because of this the mean of their squares is $2\lambda^2$. So @eq:stw-d-in-space becomes
$$ D \approx \tfrac13\,\lambda\,\bar v . $$ {#eq:stw-gas-d}

::: figure fig:stw-free-path-in-gas-and-liquid {fig=t2-01-free-path-in-gas-and-liquid width=1}
A molecule in a gas and a molecule in a liquid, each drawn at the scale of its own steps. In the gas it flies hundreds of times its own size. In the liquid it rattles between its neighbours. Drawing.
:::

::: example ex:stw-vapour-free-path (The free path from the measured D)
Read @eq:stw-gas-d backwards. For water vapour in air at 25 °C, $D$ is measured, and the mean speed is 592 m/s:
$$ \frac{3\times\qty{2.5e-5}{m^2/s}}{\qty{592}{m/s}} = \qty{1.3e-7}{m} , $$
or 0.13 µm. One flight takes 0.2 ns.

*Look back.* For the molecules of air themselves an article gives 0.068 µm [@wikipediameanfreepath2026]. Our number has the same size, and it is a free path that we did not have to measure.
:::

What does this foretell? In a thinner gas the free path is longer, so $D$ is larger. At half the pressure it doubles. In a warmer gas the molecules are faster *and* the gas is thinner. The measured rule for water vapour in air is a power of the kelvin temperature with the exponent 2.07 [@marreromason1972]. Common gases at room conditions have a $D$ near 10⁻⁵ m²/s. Light and small ones have more, heavy and large ones less.

## In a liquid: a cage that opens {#sec:stw-liquid}

A liquid is full. A water molecule has its neighbours at arm's length all around, and there is no flight. It rattles in a cage of neighbours. Now and then the cage opens a little, and the molecule slips into the next one (@fig:stw-cage-that-opens).

::: figure fig:stw-cage-that-opens {fig=t2-01-cage-that-opens width=1}
One molecule leaves its cage. Most of its moves lead back to the place where it was. Drawing.
:::

::: example ex:stw-step-in-water (A step in water)
Water has $D = 2.3\times10^{-9}$ m²/s at 25 °C, measured for water in water [@dietrich2018]. Say one step is the room of one molecule, 0.31 nm. How long does a step take?
$$ t_1 = \frac{(\qty{3.1e-10}{m})^2}{6\times\qty{2.3e-9}{m^2/s}} = \qty{7.0e-12}{s} , $$
seven picoseconds. Without neighbours the molecule would cross 0.31 nm in 0.5 ps.

*Look back.* So the molecule rattles a dozen times before it gets away. The step of one molecule is our picture, and in real water the moves have many sizes. The size of the answer is right, and the second digit means nothing.
:::

Compare with the gas. A step in the liquid is four hundred times shorter, and the speed of the molecule between two hits is the same. So nearly all of the factor of ten thousand comes from the short step and from the cage. This holds for all common liquids: $D$ is near 10⁻⁹ m²/s for small molecules. Sugar is larger, and it has about half of $10^{-9}$. A protein or a chain has less, because it must push more neighbours aside. Thick syrup has less, too.

## In a solid: waiting for a gap {#sec:stw-solid}

In a crystal each atom has its place, and the places next to it are taken. An atom can only move when a neighbour place is empty, or when it is small enough to slip through. So $D$ in a solid can be nearly anything. Hydrogen slips through iron at 10 °C with $1.7\times10^{-13}$ m²/s. Aluminium in copper has $1.3\times10^{-34}$ m²/s at 20 °C [@wikipediadiffusivity2026].

::: example ex:stw-metal-stays (A nanometre in a metal)
How long does an aluminium atom in copper need for one nanometre, at room temperature?
$$ t_L = \frac{(\qty{1.0e-9}{m})^2}{2\times\qty{1.3e-34}{m^2/s}} = \qty{3.8e15}{s} , $$
about 120 million years.

*Look back.* Nobody can wait for such a small $D$. We take it as a number that was measured hot and carried down to 20 °C by a rule, although the table does not say so. Keep only the message: a metal at room temperature stays as you made it.
:::

Warmth changes this fast. In 1896 William Roberts-Austen told how gold creeps into *solid* lead below its melting point [@philibert2005]. The constants that belong to his numbers give about $1\times10^{-11}$ m²/s at 200 °C. That is a fiftieth of sugar in water, in a block of metal. The typical distance after ten days is 4 mm.

## One line for all {#sec:stw-scale-of-d}

::: figure fig:stw-scale-of-d {fig=t2-01-scale-of-d width=1}
$D$ on one line in powers of ten. Gases sit close together near $10^{-5}$ m²/s, and small molecules in liquids near $10^{-9}$. Solids are spread over the rest of the line. The numbers are measured, and that of aluminium in copper is carried down from hot metal.
:::

| | Step | What holds it back | $D$ in m²/s | 1 mm takes |
| --- | --- | --- | --- | --- |
| gas | 0.1 µm | a hit now and then | 10⁻⁵ | 0.05 s |
| liquid | 0.3 nm | the cage | 10⁻⁹ | 8 min |
| solid | 0.3 nm | no empty place | 10⁻¹¹ to 10⁻³⁴ | from half a day to never |

These are the numbers to keep in your head: *minus five, minus nine, and far below* (@fig:stw-scale-of-d). With them you can guess the clock for things that stand in no table.

::: figure fig:stw-d-of-water {fig=t2-01-d-of-water-with-temperature width=1}
The measured $D$ of water in water between 0 and 50 °C. Warm water lets its molecules go three and a half times as fast as water at the freezing point. The line only joins the points.
:::

A liquid gets faster when it gets warm, because the cages open more often. For water, $D$ goes from 1.13 to $3.97\times10^{-9}$ m²/s between 0 and 50 °C [@dietrich2018]. In the same range the kelvin temperature grows by only 18 %. So warmth helps the clock, by a factor of two or three. It does not save the cup. At 50 °C the top would be half as sweet after 11 days in place of 20. @lab:stw-water-from-self looks closer at these numbers.

::: check chk:gas-liquid-solid
1. Guess $D$ for ethanol vapour in air, for ethanol in water, and for silver in glass at room temperature. Give a power of ten or say that you cannot.
2. The air in a balloon high up has a tenth of the pressure on the ground. What happens to the free path, to $D$, and to the time for 1 cm?
3. In some solid a molecule moves ten thousand times as slowly as in a common liquid. How long does it need for 1 mm?
:::
