---
title: Layer by layer from a gas
---

The fourth parcel holds a chip, and the letter says that there is a layer on it. You see none. Is the letter wrong?

## A layer that nobody sees {#sec:rte-nobody-sees}

::: definition def:rte-film (Thin film) {concept=thin-film lean="none: a name for a form, with nothing to prove"}
A **thin film** is a solid layer on another solid that is thin compared with its width. It is held by the solid below it, which is called the *ground* here.
:::

The skin of an apple is no thin film in this sense, for you can peel it off and hold it. A film of 100 nm cannot stand by itself. It lives on its ground, and many of its properties come from there. You have met such films without any workshop. A piece of aluminium in air has one: a skin of its own oxide, about 5 nm thick, and it grows again when you scratch it [@wikipediaaluminiumoxide2026].

How do you know that a film is there, and how thick it is? Weigh.

::: example ex:rte-layers (Grams for a square metre)
*Given.* A film of alumina is 100 nm thick, and it covers one square metre. The density is 3.99 g/cm³. What is its mass? And how many rounds were needed, if each round adds 0.1 nm [@huang2026]?

*The mass.* The volume is $\qty{1}{m^2}\times\qty{100e-9}{m} = \qty{1e-7}{m^3} = \qty{0.1}{cm^3}$. This is 0.40 g.

*The rounds.* $100/0.1 = 1000$.

*A layer of one unit.* One unit $\ce{Al2O3}$ takes the volume $M/(\rho N_\mathrm{A}) = \qty{4.24e-23}{cm^3}$. As a small cube it has an edge of 0.35 nm. So one round gives less than a third of a full layer of units.

*Look back.* For a balance 0.40 g is easy. But the chip in the parcel has no square metre. It has one square centimetre, so its film weighs 40 µg, and that is the work of a good balance. For the second guess at the beginning of the chapter: a sheet of paper is about 0.1 mm thick, and that is a *thousand* films of 100 nm.
:::

Why a round gives less than a layer, you will see in a moment.

## Atoms in a line {#sec:rte-in-a-line}

There are two ways to bring a solid out of a gas onto a ground, and they differ in one question. Does an atom stay where it lands first?

In the first way it does. Atoms leave a source, fly through an almost empty room and hit the ground. Where they hit, they stick. In such an empty room an atom meets no other one on its way, so it flies in a straight line, like light from a lamp. And like light it leaves a shadow.

::: figure fig:rte-landing {fig=m3-11-landing-in-a-line width=1}
Atoms from one side meet a step. On the top the film is thick, on the wall it is thin, and in the shadow there is nothing. A flat model: each atom stays where it lands.
:::

For a flat plate this is good. It is quick, and you may take almost any metal. A mirror needs no more. But a chip of today is no flat plate. It is full of walls and deep ditches, and a film that has a gap at a corner is worth nothing when it has to keep two metals apart.

## A surface that is full {#sec:rte-full-surface}

In the second way the molecules are picky. They stick only to a *place*, a spot of the surface where they can make a bond. If the place is taken, the molecule goes back into the gas and tries it somewhere else.

::: figure fig:rte-one-layer {fig=m3-11-one-layer-and-full interactive=rte-one-layer-and-full width=1}
A surface with 30 places. Molecules come one after the other to places by chance. Those that find a free place stay, and the others leave again. The line grows fast at first, and then it stops by itself. A model.
:::

Look at the curve. The first molecules nearly always find a free place. Later most of them come in vain. In the end the surface is full, and then it does not matter whether a hundred more come or a million. *The surface counts, and the workshop does not have to.*

This idea is half of a clever trick. The other half is a second kind of molecule. The room is swept empty, and then the second kind comes. It fits onto the first kind, and only there, and it takes away what the first kind had carried along and what the solid does not want. The surface is full again, and it now has places for the first kind. One round is over. Then the next one begins.

Now you see why a round gives less than a full layer. The molecules of the first kind are large. One of them covers the places next to it, as a person with a wide coat takes two seats. And nobody needs a clock or a ruler for the thickness. *You count rounds.*

The idea came up twice. In the 1960s Valentin Aleskovsky and Stanislav Koltsov worked on it in Leningrad. In 1974 Tuomo Suntola found it again in Finland, for flat screens [@wikipediaatomiclayerdeposition2026]. For decades few people had a use for it. Then the parts on the chips got so small that nobody could do without it.

The molecules that carry the metal are no harmless guests. Many of them are poisonous or catch fire in air, and so this work is done in closed machines by trained people.

## The same in each corner {#sec:rte-each-corner}

What does the surface that counts do in a ditch? The molecules get into it, bump from wall to wall and try each place. Give them time, and the bottom is as full as the top. A shadow does not exist, for nobody needs a straight way.

::: figure fig:rte-corner {fig=m3-11-corner-of-a-trench width=1}
The same narrow ditch with two films. Left: atoms in straight lines close the mouth and leave a hole below. Right: each round adds the same thickness on all walls, till the ditch is full. Models.
:::

So the second way gives an even skin on walls, in corners, on the inside of tiny pores. It has two prices. It is slow, for a thousand rounds need their time. And it can end the job that it began. In a ditch of the width $w$ both walls grow. When the film has the thickness $w/2$, the walls touch, and nothing more gets in.

Does the first round always work? No. The ground must *have* places for the first kind. On a ground without them only a few spots start, and islands grow round them. The film becomes a film only when the islands have met. Before that, it is a crowd of dots, and this is a sign that you can look for.

::: figure fig:rte-count-the-layers {fig=m3-11-check-count-the-layers width=1}
For the question below. The thickness of three films against the number of rounds. Invented numbers.
:::

::: check chk:layer-by-layer-from-a-gas
1. In @fig:rte-count-the-layers, how much does film P get in each round? How many rounds does it need for 50 nm?
2. Film Q was made with the same two kinds of molecules on another ground. What happened in its first 40 rounds?
3. For film R somebody swept the room badly, so that both kinds of molecules were there at the same time. Why does it grow faster, and what is lost?
4. A ditch is 60 nm wide. After how many rounds of 0.1 nm is it closed?
:::
