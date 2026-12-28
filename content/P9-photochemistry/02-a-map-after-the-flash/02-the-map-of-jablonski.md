---
title: The Map
---

Aleksander Jabłoński had studied the violin at the conservatory in Warsaw before he chose science for good. In 1933 he thought about substances that glow long after the light has gone out. He concluded that a molecule can get stuck on a level that lies below the one where it arrives. He drew lines above one another, for the energy, and arrows between them. The drawing has kept his name [@wikipediajablonskidiagram2026; @wikipediajablonski2026].

::: definition def:jab-diagram (Jabłoński diagram) {lean="none: a definition, with nothing to prove"}
A **Jabłoński diagram** shows the electronic states of a molecule as lines whose height is the energy. Thick lines are the states without extra shaking. Thin lines above them are the same states with more shaking. States with the same spin stand above one another. Arrows show the ways from one line to another.
:::

## Four names {#sec:jab-four-names}

The names of the lines are short. S means [[singlet-and-triplet>|singlet]]: the spins of all electrons are in pairs. T means triplet: two spins point the same way. The number counts from below. So S₀ is the state in which molecules spend their days, the *ground state*. S₁ is the first excited singlet, S₂ the second. T₁ is the lowest triplet, and it stands to the side.

::: figure fig:jab-map {fig=p9-02-map-drawn-step-by-step width=1 interactive=map-drawn-step-by-step}
The map grows in six steps. Step 1: the ground state. Step 2: the excited singlets, and the triplet to the side. Step 3: the fine rungs. Step 4: light goes in. Step 5: heat goes out, and the molecule waits on the lowest rung of S₁. Step 6: the three ways out of it.
:::

Take a pencil and draw @fig:jab-map once yourself, without looking. Most people forget one of three things: the rungs, the shift of T₁ to the side, or that T₁ is *lower* than S₁.

Why is it lower? Two electrons with the same spin keep out of each other's way, and this pays for the triplet. Many books add that such electrons push each other less. For helium that part is wrong, as you saw in @sec:spi-who-lowers. For this chapter the result is enough: *the lowest triplet lies below the first excited singlet*, in nearly every molecule.

## Three kinds of arrows {#sec:jab-arrows}

::: figure fig:jab-arrows {fig=p9-02-straight-and-wavy width=1}
The arrows of the map. A straight arrow is a photon. A wavy arrow has no photon. A dashed arrow to the side turns a spin.
:::

*A straight arrow is light.* Up: a photon is taken. Down: a photon is given. From S₁ down to S₀ this is *fluorescence*. We call it the *glow*. From T₁ down to S₀ it is the afterglow of Chapter 4.

*A wavy arrow is a way without light.* There are two of them, and people mix them up. So let us be exact.

::: definition def:jab-vibrational-relaxation (Vibrational relaxation) {lean="none: a definition, with nothing to prove"}
In **vibrational relaxation** a molecule gives its extra shaking to its neighbours. It stays in the same electronic state and goes down the fine rungs, until it is as warm as the liquid.
:::

::: definition def:jab-internal-conversion (Internal conversion) {lean="none: a definition, with nothing to prove"}
In **internal conversion** a molecule goes from one electronic state to a lower one with the same spin, and no light comes out. In the first moment no energy leaves the molecule. The energy of the cloud becomes shaking.
:::

So internal conversion goes *sideways*, from the lowest rung of S₂ to a high rung of S₁ at the same height. On many maps it is drawn as a wavy arrow that points down, because the cooling follows at once. It is better to think of two steps. First the cloud pays the atoms. Then the atoms pay the liquid.

*A dashed arrow to the side turns a spin.* It goes from S₁ to T₁, at the same height as well, and its name is [[intersystem-crossing>]]. A spin does not turn easily, so this way is often slow. Chapter 4 is about it. Here you need to know only that it is a way out of S₁.

::: check chk:jab-read-the-map
@fig:jab-check-map has a map with four arrows that have lost their names.

1. Give each arrow its name: absorption, vibrational relaxation, internal conversion, fluorescence, or change of spin. One name is left over.
2. At which of the arrows does the molecule change its energy, and at which does the energy only change its form inside the molecule?
:::

::: figure fig:jab-check-map {fig=p9-02-check-read-the-map width=1}
For @chk:jab-read-the-map. The arrows A to D belong to one map.
:::

## One map, many molecules {#sec:jab-many-molecules}

Here is the danger. You see a drawing with arrows, and you begin to read it from left to right, like a cartoon. The molecule goes up, then down a bit, then it glows, then it crosses to T₁, then it glows once more. It is a nice story. *No molecule has ever lived it.*

A molecule on the lowest rung of S₁ takes *one* of the arrows. If it glows, it is back in S₀ and will never see T₁. If it crosses to T₁, it will not glow from S₁. The map shows all the arrows because it speaks of many molecules, or of one molecule that may choose.

::: figure fig:jab-many {fig=p9-02-many-molecules-one-map width=1}
Thirty molecules and one map. Each dot is one molecule and stands where it left S₁: 12 as light, 17 as heat, 1 to the triplet. The dots are shared out by the shares of the invented dye in @ex:jab-three-ways.
:::

::: misconception mis:jab-visits-all (An excited molecule goes through all the levels of the map)
*Why people think so.* The map is drawn like a road, and we read drawings from left to right.

*What is wrong* (@sec:jab-many-molecules). The levels S₂, S₁ and T₁ are not stops on one road. From the bottom of S₁ each molecule takes one way out. The map puts the ways of all molecules into one picture.

*A test.* Take the 30 molecules of @fig:jab-many. If each of them went through all levels, there would be 30 photons and 30 triplets. There are 12 and 1.
:::

::: figure fig:jab-story-or-set {fig=p9-02-error-one-molecule-visits-all width=1}
The same arrows, read as a story (crossed out) and as a set of ways. On the right the thickness says how many take each way.
:::

## What the map hides {#sec:jab-hides}

A map of a city does not show the weather. This one leaves out a lot, too.

::: figure fig:jab-hides {fig=p9-02-what-the-map-hides width=1}
What the map does not tell: where the molecule is, which shape it has, and who stands beside it.
:::

- *There is no axis to the right.* The place of T₁ at the side means "other spin" and nothing else. No atom moves to the right.
- *There is no shape.* Two molecules can have the same map and look different. When a bond turns or breaks, this map is not enough, and Chapter 9 draws another one.
- *There is no neighbour.* Oxygen or salt in the water can take the energy away. Chapter 6 adds such an arrow.
- *There are no speeds.* All arrows look alike, although one of them can be a million times quicker than the next. This is the worst gap, and we close it now.
