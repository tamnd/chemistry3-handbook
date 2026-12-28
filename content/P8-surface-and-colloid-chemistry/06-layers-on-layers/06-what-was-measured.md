---
title: What Was Measured
---

You can now get a number, defend it and write it down. One question is left, and it is the hardest. *Is there an area in the powder that has this size?*

## A hole with room for two {#sec:bet-hole-for-two}

The BET equation tells of a floor under an open sky. A molecule lands, another one lands on it, and there is always room above. Now put a second wall over the floor, two molecules away (@fig:bet-hole).

::: figure fig:bet-hole {fig=p8-06-hole-with-room-for-two width=1}
Left, a wide pore: a first layer, a second one, and room above. In the middle, a hole of 0.9 nm: each wall has its layer, and there is no place for a second. Right, a hole of 0.5 nm: one molecule touches both walls. A tile on which wall?
:::

In the narrowest hole a molecule sits on two walls at once. The count of the molecules is right. But each one covers *two* pieces of wall, and we give it one tile. In a hole that is three molecules wide the one in the middle touches no wall, and still we count its tile. So the number can be too small or too large. It depends on the hole, and the equation does not know the hole.

What does $n_\mathrm{m}$ count there? How many molecules go in before the holes are full. This is a useful number. It says how much gas the solid can hold. It is a *room* that has been written in square metres.

The committee that writes the recommendations knows this. The study of 2022 cites its words: with fine holes one needs "extreme caution", and the result is an "apparent surface area, which may be regarded as a useful adsorbent 'fingerprint'" [@osterrieth2022]. A fingerprint tells one powder from another. It does not tell you how large the hand is.

::: definition def:bet-area (BET area) {lean="none: a definition"}
The **BET area** of a solid is the number $n_\mathrm{m} N_\mathrm{A} a$ that comes from a fit of the BET equation. The gas, the temperature, $a$ and the window belong to it. It is near the area of the walls when the walls are open and the gas makes layers on them.
:::

So say "BET area", and mean both words.

## A ruler finds what is as long as the ruler {#sec:bet-ruler}

There is a second reason for care, and it holds for all powders. Walk around an island with a stick of one metre, and then with one of ten metres. The long stick cuts across each small bay. So the short one finds more coast.

::: figure fig:bet-coast {fig=p8-06-rough-line-longer width=1}
One rough line, measured with a long and a short ruler. The short one goes into the bays.
:::

A molecule is a ruler too. A nitrogen, 0.43 nm wide, does not feel a crack of 0.3 nm. A smaller molecule does. So a rough solid has no area *as such*. It has an area for nitrogen, one for water, and one for a large dye. And this is no weakness of the method. If you want to know how much dye a powder takes up, the area for the dye is the one that you need.

## Other gases {#sec:bet-other-gases}

| Gas | Tile, nm² | Good for |
| :----------- | ------: | :------------------------------------- |
| Nitrogen, N₂ | 0.162 | most powders, from about a square metre in the tube |
| Argon, Ar | 0.166 | walls with charges, because argon is a ball without a charged end |
| Krypton, Kr | 0.202 | little area, because less gas stays outside the solid |

: Three gases and their tiles, as the program BETSI uses them [@betsi2026].

::: figure fig:bet-other-gases {fig=p8-06-other-gases width=1}
What each gas is good for. A nitrogen has two ends and can turn on a charged wall. An argon cannot turn.
:::

Why would one take krypton? Think of the instrument. It counts what is missing from the gas. If the solid has little area, little is missing, and the difference of two large numbers drowns in their errors. Krypton at 77 K has a small vapour pressure. So at the same $x$ there is far less gas in the tube, and the little that is missing shows. *It is the old trick: if you cannot make the signal larger, make the background smaller.*

## Water on food {#sec:bet-water-on-food}

In E3 you met the sorption curve of a food (@def:jam-sorption-isotherm), and an equation with three constants (@law:jam-gab). Now you know where it comes from. Put $K_\mathrm{G} = 1$ in it, and it is the BET equation, with $a_\mathrm{w}$ for $x$. The third constant says that the towers of water on starch are a little less stable than liquid water.

::: figure fig:bet-water-in-food {fig=p8-06-water-in-food width=1}
Water on a biscuit, the model of @fig:jam-damp-biscuit, with a BET curve fitted to the part between 0.05 and 0.35. At the start they are one. Then BET builds its towers too high.
:::

And here the word *area* breaks. In E3 the fit gave for a powder of dried mango a first layer of 16.1 g of water for each 100 g (@sec:jam-two-curves). With a tile of 0.105 nm² for water this is 565 m²/g. But a grain of sugar has no walls inside. The water goes *into* it, between the molecules. The fit is good, the constant is useful for a packer, and there is no such area anywhere in the mango.

This is the sentence to take with you. *A good fit can give a number that has a use, a unit and a name, and still not be the thing that its name says.*

::: check chk:bet-measured
1. In a hole one molecule wide each molecule touches two walls. Is the BET area larger or smaller than the area of the walls?
2. Why can the area for a large dye be smaller than the area for nitrogen?
3. A sheet of paper has an area of 0.12 m² on its two sides. Would you take nitrogen or krypton to find out how rough it is? Why?
4. Finish the sentence: "This carbon has a BET area of 1092 m²/g, and that means ______."
:::
