---
title: Heat crosses a slice
---

A slab has a hot face and a cold face. Heat goes from the hot face to the cold one, all the time, and nobody pushes it.

## Atoms hand the shaking on {#sec:cdc-shaking}

In a hot place the atoms shake hard. In a cold place they shake less. An atom that shakes hard hits its neighbour, and the neighbour then shakes harder. So the shaking goes on from atom to atom, and no atom leaves its place (@fig:cdc-shaking-goes-on). This is conduction.

::: figure fig:cdc-shaking-goes-on {fig=t2-03-shaking-goes-on width=1}
A row of atoms in a solid. The one on the left shakes hard. It hands a part of its shaking to the next one. The atoms stay, and the heat goes on. Drawing.
:::

A metal has a second way. Its loose electrons run through the whole piece and take energy with them. That is why a metal spoon in a hot soup gets warm at the handle, and a wooden one does not.

In a gas there is no row of neighbours. The molecules fly, meet and share their energy. There are few of them in each cubic centimetre, so a still gas is a bad way for heat.

Count what goes through. The **heat flux** $J_q$ is the heat that crosses one square metre in one second. Its unit is W/m², because a watt is a joule in each second. This is the same kind of number as the flux of sugar in Chapter 1 (@def:stw-molar-flux), with joules in place of moles.

## The slope drives the heat {#sec:cdc-fourier}

What sets the size of this flux? Try a slab in your head.

- Make the hot face twice as much hotter than the cold one. Then each atom hands on twice as much.
- Make the slab twice as thick. Then the same fall is spread over twice as many atoms, and each one hands on half as much.

So only the *slope* of the temperature counts, the fall for each metre. This is what Joseph Fourier wrote down.

::: law law:cdc-fourier (Fourier's law) {lean="none: a law of nature"}
In a still body the heat flux goes down the slope of the temperature:
$$ J_q = -\lambda\,\frac{\mathrm dT}{\mathrm dx} . $$ {#eq:cdc-fourier}
The factor $\lambda$ is the **thermal conductivity** of the material, in W/(m K). For a flat slab of the thickness $d$ with the faces $T_1$ and $T_2$ this gives
$$ J_q = \lambda\,\frac{T_1 - T_2}{d} . $$ {#eq:cdc-slab}
:::

The minus sign says "down". When the temperature falls to the right, $\mathrm dT/\mathrm dx$ is negative, and the flux to the right is positive. A slope needs no zero of temperature, so kelvins and degrees Celsius give the same number here.

::: figure fig:cdc-three-laws-second-card {fig=t2-03-three-laws-second-card width=1}
Three cards, one drawing. Momentum, heat and molecules each go down their own slope. Two of the cards are full now, and Chapter 4 comes back to the third one.
:::

Look at the three cards in @fig:cdc-three-laws-second-card. The law of Fick from @law:stw-fick has the same shape. This is more than a nice pattern. It means that whatever you learn about heat in a slab you know for sugar in a slab as well.

## Ten thousand times from air to copper {#sec:cdc-conductivity}

| Material | $\lambda$ in W/(m K) |
| --- | ---: |
| still air | 0.026 |
| mineral wool | 0.04 |
| dry cloth | 0.05 |
| wood, across the grain | 0.15 |
| still water | 0.60 |
| brick | 0.7 |
| window glass | 1.0 |
| stainless steel | 16 |
| aluminium | 235 |
| copper | 400 |

These numbers are rounded for this book from a table with many measured values [@wikipediathermalconductivities2026]. Woods differ by a factor of three among each other, and bricks do so as well. So use the first digit and do not trust the second one.

::: figure fig:cdc-ladder-of-conductivity {fig=t2-03-ladder-of-conductivity width=1}
The same table as a ladder in powers of ten. Air is at the bottom and copper at the top. Wool, cloth and wood stand close to air, because they are full of it.
:::

Read the ladder from below (@fig:cdc-ladder-of-conductivity). Still air is the best thing to wrap a house in, and it costs nothing. The trouble is that air does not stay still. It rises where it is warm and sinks where it is cold, and it takes heat with it. So people put something into the air that holds it: glass threads, wool, feathers, bubbles in a foam. *Lagging is air that cannot run away.* The threads themselves only make it a little worse, 0.04 in place of 0.026.

::: example ex:cdc-one-layer (The same fall through brick and through wool)
A layer of 1 m² has faces of 17 °C and 2 °C. How much heat goes through 25 cm of brick, and how much through 10 cm of mineral wool?

*Brick:*
$$ J_q = \qty{0.7}{W/(m.K)}\times\frac{\qty{15}{K}}{\qty{0.25}{m}} = \qty{42}{W/m^2} . $$
*Wool:*
$$ J_q = \qty{0.04}{W/(m.K)}\times\frac{\qty{15}{K}}{\qty{0.10}{m}} = \qty{6.0}{W/m^2} . $$

*Look back.* The wool is thinner, and it lets through a seventh. How much brick would do the same as 10 cm of wool? You need the same $d/\lambda$: $0.10\times0.7/0.04 = 1.75$ m. Nobody builds that.
:::

## Why the fall is a straight line {#sec:cdc-steady}

Take a thin slice out of the middle of the slab. Heat comes in on the left and goes out on the right. If more came in than goes out, the slice would get warmer. After some time nothing changes any more. Then the same heat goes in and out, and this holds for each slice in the slab. The same flux in the same material means the same slope at each place. So the temperature falls along a *straight line*.

This is the balance of @sec:stw-slice once more. The flux is steady, and the slab is not in equilibrium. Heat streams through it all the time, and somebody has to pay for this heat on the hot side.

Be careful with two words. *Steady* means that nothing changes with time. *Even* means that the temperature is the same everywhere. A house wall in winter can be steady. It is not even, or the heating would cost nothing.

::: figure fig:cdc-check-slab {fig=t2-03-check-slab width=1}
Four slabs of the same material with the same two temperatures. The first is the one to compare with.
:::

::: check chk:heat-crosses-a-slice
1. Look at the slabs in @fig:cdc-check-slab. Slab B is twice as thick as A, slab C has twice the area, and slab D has both. Compare the *flux* and the *total heat* in each second with those of A.
2. A layer of cloth is 4 mm thick, and its faces have 33 °C and 25 °C. How large is the flux?
3. In a wall of one material the temperature falls by 3 K in the first centimetre and by 2 K in the last one. Is the wall steady? Is it getting warmer or colder?
:::
