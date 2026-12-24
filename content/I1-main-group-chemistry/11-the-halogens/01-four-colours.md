---
title: Four colours
---

Why has a gas a colour at all? The air has none. Nor have steam, helium and natural gas. Among the elements that are gases at room temperature only two have a colour that you could see in a bulb, and both are in this chapter.

## The light that is missing {#sec:hal-light-that-is-missing}

White light goes into a bulb, and coloured light comes out. The gas has not added anything. It has taken a part away, and you see the rest. So the colour of a gas is a message about the light that it keeps.

::: figure fig:hal-three-views-iodine {fig=i1-11-three-views-iodine width=1}
Iodine in three views: a violet vapour in a closed bulb, pairs of atoms, and the step of an electron that takes the green light. The bulb and the particles are drawn.
:::

@fig:hal-three-views-iodine shows how iodine does it. A photon meets a molecule $\ce{I2}$, and an electron of the molecule goes from a filled orbital to an empty one. This works only if the photon brings the right amount of energy. Then it is gone.

::: definition def:hal-gap (Gap) {lean="none: a definition, with nothing to prove"}
The *gap* of a molecule is the energy of the step from its highest filled orbital to its lowest empty one. In this chapter we read it from the spectrum: it is the energy of the photons that the molecule takes away most often.
:::

The wavelength of such a photon and its energy belong together by @law:lin-photon. In the units of this chapter:
$$ E = \frac{\qty{1239.84}{eV.nm}}{\lambda}. $$ {#eq:hal-gap}

::: example ex:hal-gap-of-iodine (From green light to a gap)
Iodine vapour takes most light away at 525 nm [@atkinson2007]. This is green. The gap is
$$ E = \frac{\qty{1239.84}{}}{525} = \qty{2.36}{eV}, $$
or $2.36 \times 96.485 = \qty{228}{kJ/mol}$. Now go the other way. Which light would a gap of 3.76 eV take? $1239.84/3.76 = \qty{330}{nm}$, and this is ultraviolet. You do not see that it is missing.
:::

## Four gaps in a row {#sec:hal-four-gaps}

@fig:hal-colours-over-gaps has the measured bands of the four gases, one below the other.

::: figure fig:hal-colours-over-gaps {fig=i1-11-colours-over-gaps width=1}
How strongly the four gases take light, each curve scaled to its own highest point. The coloured strip marks what an eye can see. Data: [@kellerrudek2013] for fluorine and for bromine above 500 nm, [@atkinson2007] for the rest.
:::

| | strongest at | gap | what is taken from the light that you see | what stays |
| --- | --: | --: | --- | --- |
| $\ce{F2}$ | 284.5 nm | 4.36 eV | a trace of violet | nearly colourless |
| $\ce{Cl2}$ | 330 nm | 3.76 eV | some violet and blue | pale yellow green |
| $\ce{Br2}$ | 415 nm | 2.99 eV | violet, blue, much of the green | red brown |
| $\ce{I2}$ | 525 nm | 2.36 eV | green and yellow | violet |

The gap becomes smaller from fluorine to iodine, by 0.6 to 0.8 eV at each step. So the band moves from the ultraviolet into the light that you see. For chlorine only the foot of the band reaches in. At 330 nm the gas takes 27 times more light than at 420 nm, and at 460 nm there is hardly anything left. This is why chlorine looks pale. The peak of bromine stands at the violet end, and its long foot covers the blue and the green. For iodine the peak stands in the middle.

There is a second reason for the pale bulbs on the left. At its best wavelength one molecule of iodine takes about 100 times more light than a molecule of fluorine does at its own. So the colour does not only move, it also gets stronger.

@fig:hal-gap-slider lets you do the step yourself: move the gap, and see which part of the light is lost.

::: figure fig:hal-gap-slider {fig=i1-11-gap-slider width=1 interactive=gap-slider}
From a gap to a colour, for four gaps. The band is a model with one width for all, so the colours are estimates. On the site you move the gap, and the bulb follows.
:::

## Why does the gap shrink? {#sec:hal-why-the-gap}

Go back to the picture of P1: two atoms come together, and their orbitals make lower and higher ones (@sec:the-second-row). The outer shells of two halogen atoms make eight orbitals, and in the molecule all of them are filled but one, the highest. It lies high because it pushes the two atoms apart. How high? That depends on how much the two outer orbitals overlap.

The atoms get larger down the column. Their centres move apart, from 141 pm in $\ce{F2}$ to 267 pm in $\ce{I2}$, and the outer electrons spread over more room. So the orbitals overlap less, and the empty level lies not so far above the filled one. @fig:hal-levels-of-a-halogen draws this to scale.

::: figure fig:hal-levels-of-a-halogen {fig=i1-11-levels-of-a-halogen width=0.95}
The highest filled and the lowest empty level of the four molecules. Only the distance between the two is to scale. All filled levels are drawn at one height.
:::

The photon does more than lift an electron. The orbital above pushes the atoms apart, so the molecule of chlorine breaks. This shows in the numbers. To pull $\ce{Cl2}$ apart into two atoms costs 243 kJ/mol, and light below 492 nm brings at least this much. Light of the band at 330 nm brings 363. The rest becomes speed. P4 has a chapter on what such atoms can start.

## One iodine, two colours {#sec:hal-two-liquids}

Iodine vapour is violet. Dissolve the element, and the colour depends on the liquid. In a liquid like hexane it stays violet as in the bulb. In water and in alcohols it turns brown [@wikipediaiodine2026]. Here no new element was made. When the liquid goes away, the same dark crystals come back.

::: figure fig:hal-iodine-in-two-liquids {fig=i1-11-iodine-in-two-liquids width=0.95}
The same molecule in two liquids. On the left nothing touches the empty orbital, and iodine is violet as in the gas. On the right a lone pair of oxygen leans on it, the step gets larger, and the colour is brown. Drawn, and not something to try: iodine stains and harms.
:::

@fig:hal-iodine-in-two-liquids has the reason. The empty orbital of $\ce{I2}$ sticks out at both ends of the molecule. A lone pair of an oxygen atom can lean into it. Nothing is transferred as a whole, but the empty level is pushed up a little. The gap grows, the band moves from the green toward the blue, and what stays is brown. The gases in the bulbs have no neighbours, so there we see the molecules as they are.

## The fifth one {#sec:hal-astatine}

Below iodine stands astatine. What colour has it? Nobody knows, because nobody has ever seen a piece. All its atoms fall apart. Of the isotope that lasts longest, half is gone after 8.1 hours. The whole Earth has about 0.07 g of it at any time, always new and always on its way out [@rothe2013].

And yet two of its numbers are known to six digits. A beam of single atoms and three lasers are enough. To take one electron from an astatine atom costs 9.31751 eV [@rothe2013]. To give one to it pays 2.41578 eV [@leimbach2020]. Before that work, all that was known about astatine and light came from one sample of 70 nanograms, less than a grain of dust [@rothe2013].

::: figure fig:hal-astatine {fig=i1-11-astatine width=0.95}
What is known of the fifth halogen. Left: how fast it goes. Right: the energy to take one electron from a single atom. The last point is astatine, and there is no point for its colour.
:::

@fig:hal-astatine shows how well the atom fits into its column. A colour, however, belongs to molecules and to solids, and nobody has had enough atoms for one. You can still make a forecast, with an honest band of doubt. The lab @lab:hal-gaps-and-colours asks you for it.

::: figure fig:hal-check-which-colour {fig=i1-11-check-which-colour width=0.9}
For the check: the band of a gas that does not exist.
:::

::: check chk:four-colours
1. What colour do you expect for the gas of @fig:hal-check-which-colour? What is its gap?
2. Somebody says: "Fluorine takes light with *more* energy than iodine, so it must have the stronger colour." What is wrong?
3. Light of 700 nm shines on chlorine. Can it break the molecule? Bromine needs 193 kJ/mol. Can green light of 530 nm break it?
4. Iodine is brown in alcohol. Is the gap there larger or smaller than in the vapour?
:::

The colours follow the size, step by step, without a surprise. So does nearly everything in a column of the table. The next section has the number that does not follow.
