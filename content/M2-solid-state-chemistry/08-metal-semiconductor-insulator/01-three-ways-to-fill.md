---
title: Three ways to fill
---

In Chapter 7 the bands were ladders, and we asked where the rungs are. Now we pour electrons in, from the bottom, two on each rung. When all are seated, look at the last one and ask one question: *is there a free rung just above it?*

## Why a full band is silent {#sec:mse-full-is-silent}

A current is a crowd that moves in one direction. In a metal without a battery the electrons move too, and fast. But for each one that runs to the right, another runs to the left, and the sum is zero.

You can see this in the band. For each wave that turns to the right as you go along the chain there is one that turns to the left, with the same energy. Both are filled. To get a current, some electrons must change from a wave to the left into a wave to the right. For this they need *free seats*, and these must be close, because a battery gives an electron only a tiny push between two atoms.

In a half-filled band this is easy. Just above the last filled rung comes the next one, a millionth of an electronvolt higher (@ex:rtb-step). A few electrons move over, and the wire carries a current.

In a full band there is no free seat. Every wave to the right is taken and every wave to the left is taken, and the battery can pull as much as it likes. The electrons are not stuck. Each of them runs. They only cannot change their *sum*.

::: figure fig:mse-bottle {fig=m2-08-glass-of-water-half-full width=1}
Closed bottles as a picture for bands. Water in a half full bottle goes to one side when you tilt it. In a full bottle nothing changes.
:::

The bottles of @fig:mse-bottle say the same with water. The picture has a limit. In the bottle the water moves *through* the empty space, from left to right. In the band the electrons change their *waves*, and up and down in the drawing is energy and not a place.

::: check chk:mse-full
1. A full band has $10^{20}$ electrons that all move. Why is there no current?
2. A band has one free seat among $10^{20}$. Can it carry a current?
3. What does "tilting the bottle" stand for in the crystal?
:::

## Four pictures {#sec:mse-four-pictures}

::: figure fig:mse-three-fillings {fig=m2-08-three-fillings width=1}
Four solids at the lowest temperature. Dark rungs are filled. In the two on the left the dashed line has free seats just above it. In the two on the right the next free seat lies across the gap.
:::

So there are three ways to fill, and four pictures.

- *Half full.* Sodium brings one 3s electron for each atom. The band has two seats for each atom, so half of it is empty. Sodium is a metal, and so are copper and silver with their one outer electron.
- *Full, with an overlap.* Here the full band has company. The bottom of the next band lies lower than its top. Electrons run over into it, and now both bands have free seats. This is a metal too.
- *Full, with a gap.* The band is full, and there is a stretch without seats above it. At the lowest temperature such a solid does not conduct at all.

The gap decides the rest. If it is small, warmth or light lifts some electrons over it. If it is large, nearly none get over. So we need words for the two bands at the gap.

::: definition def:mse-valence-band (Valence band) {concept=valence-band lean="none: a definition of a word, with nothing to prove"}
The **valence band** of a solid with a gap is the highest band that is full at the lowest temperature. In most of our solids it is made of the electrons of the bonds.
:::

::: definition def:mse-conduction-band (Conduction band) {concept=conduction-band lean="none: a definition of a word, with nothing to prove"}
The **conduction band** of a solid with a gap is the lowest band that is empty at the lowest temperature. An electron that gets there finds free seats all around it.
:::

::: definition def:mse-semiconductor (Semiconductor) {concept=semiconductor lean="none: a definition of a word, with nothing to prove"}
A **semiconductor** is a solid with a gap that is so small that warmth or light lifts enough electrons over it for a current that you can measure. When you warm it, it conducts better.
:::

A solid with a larger gap is called an *insulator*. Where is the border? There is none. Silicon with 1.12 eV is a semiconductor for everybody, and diamond with 5.47 eV was an insulator in all old books. Gallium nitride with 3.39 eV is colourless like glass and is used as a semiconductor. "Enough" and "that you can measure" depend on your meter. Between a metal and the rest there *is* a sharp question: is there a gap or not?

## Count before you draw {#sec:mse-count}

How do you know how a band is filled? Count the electrons for each *cell*, the smallest piece that repeats. A band has one level for each cell, so it takes two electrons from each cell.

::: example ex:mse-count (Four solids, four counts)
*Sodium, magnesium, silicon, common salt: which ones can have a gap?*

*Sodium.* One atom in the cell and one outer electron. That fills half a band. It *must* be a metal.

*Magnesium.* Two outer electrons for each atom. That is enough to fill one band. It *can* have a gap, or an overlap.

*Silicon.* The cell of the net has two atoms, and each has four outer electrons. Eight electrons fill four bands. It can have a gap. In @fig:rtb-reading these are the four dark curves.

*Salt.* One sodium and one chlorine atom bring $1 + 7 = 8$ outer electrons, and these fill four bands, which belong to the chloride ions. It can have a gap.

*Back.* An odd number in the cell can never fill its bands, so by our picture the solid is a metal. An even number leaves both ways open. The count says "must" only in the first case. Keep this in mind for @sec:mse-odd-number, where the "must" goes wrong.
:::

## Why magnesium is a metal {#sec:mse-magnesium}

Magnesium is the test. Two electrons for each atom fill the 3s band to the last seat. By the count of seats it should be as silent as a wall. But it is a grey metal that carries current well.

Look at single atoms first. In a magnesium atom the 3s level is full, and the 3p level lies above it, empty. Now bring the atoms together. Both levels open into bands, as in @fig:rtb-distance. The p orbitals reach farther out, so their band opens faster. At some distance the bottom of the p band meets the top of the s band (@fig:mse-magnesium).

::: figure fig:mse-magnesium {fig=m2-08-magnesium-overlaps width=1 interactive=magnesium-overlaps}
The s and the p levels of a metal like magnesium at different distances of the atoms. In the metal the neighbours are 320 pm apart [@wikipediamagnesium2026]. Model with round numbers. In the moving picture you bring the atoms together.
:::

From there on the picture with two bands and a full lower one is over. The highest electrons of the s band would sit higher than the lowest free seats of the p band. So they move over, until both have the same water line. The s band is now a little less than full, the p band is a little more than empty, and *both* can carry a current.

Far apart, magnesium atoms are a vapour, and at rest a vapour does not conduct. Nothing is added to make a metal out of it. The atoms come closer, and that is all.

::: informal (Two bands at one height?)
In a picture over $k$ the two bands need not touch. The top of the lower one can lie at one $k$ and the bottom of the upper one at another. For the filling only the height counts. The water line does not ask where a seat is.
:::

::: check chk:mse-which-conducts
::: figure fig:mse-check-conducts {fig=m2-08-check-which-conducts width=1}
Four solids at the lowest temperature.
:::

1. Which two solids in @fig:mse-check-conducts conduct a current at the lowest temperature?
2. Which one will conduct first when you warm the other two?
3. Solid d has a gap in its picture. Why does this gap not matter?
:::
