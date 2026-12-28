---
title: Two Surfaces That Touch
---

In @fig:ret-hinge the molecule fell from the upper curve to the lower one at 90°, through a gap of 11 kJ/mol. We passed over it quickly. *Why does it fall there, and why so fast?*

## From a line to a surface {#sec:ret-landscape}

A molecule has more than one way to change its shape. The hinge can turn. At the same time the bonds along the chain can get longer and shorter in turns, and the hydrogen atoms can bend out of the plane. So a curve over *one* angle is a cut through something larger: a surface over many directions (@def:pas-surface). The excited molecule has a surface too, and it lies above the first one.

Two curves on a sheet of paper that come near to each other seem to have two choices only: they cross, or they keep a distance. Two surfaces have a third one. They can touch in a single point, as two cones do that stand tip to tip.

::: definition def:ret-conical-intersection (Conical intersection) {concept=conical-intersection lean="none: a definition, with nothing to prove here"}
A **conical intersection** is a shape of a molecule at which two of its electronic states have the same energy, and where the two surfaces move apart in a straight line when the shape changes in either of two directions. Drawn over these two directions, the surfaces look like two cones that meet at their tips.
:::

::: figure fig:ret-conical-intersection {fig=p9-09-funnel-between-surfaces width=1 interactive=funnel-between-surfaces}
Two surfaces of energy that touch in one point. A cut through the point shows two lines that cross. A cut beside it shows two curves with a gap. Turn the picture, and move the cut. A model: $E = \pm\sqrt{(ax)^2 + (by)^2}$ with numbers that we chose.
:::

Why two directions? For two states to have one energy, two conditions must hold at the same time: their energies without any mixing must be equal, *and* the mixing between them must be zero. With one direction to play with, you can meet one condition. The other one fails, and a gap stays. With two directions you can meet both.

So a molecule of two atoms cannot do it, as long as its two states can mix at all. It has one distance and nothing else, and its curves avoid each other. A molecule of three atoms has three ways to change, and that is enough. In large molecules such points are nothing rare. They come in endless lines and sheets, like a long seam and not like a single button [@wikipediaconicalintersection2026]. How one finds them by calculation is a matter for quantum chemistry, and we compute nothing here.

::: figure fig:ret-gap-beside {fig=p9-09-check-touch-or-avoid width=1}
For @chk:ret-touch. Three cuts through pairs of surfaces.
:::

::: check chk:ret-touch (Touch or avoid?)
@fig:ret-gap-beside shows three cuts through pairs of surfaces.

1. In which of them do the surfaces touch in the cut?
2. In which one can a molecule fall without sending out light, and in which will it hardly do so?
3. The middle cut shows a gap. Can you be sure that these two surfaces touch nowhere?
4. One of the three is a molecule of two atoms whose states can mix. Which one can it not be?
:::

## Through the funnel {#sec:ret-funnel}

Let the ball roll. In an upright pair of cones like ours, all slopes of the upper surface near the point lead to it, as the walls of a funnel lead to its hole. The molecule need not hit the point itself. Close beside it the gap is small, and it falls there too. It comes out on the lower surface, and there everything falls away on all sides. (Real cones can lean to one side. Then some of the slopes lead past the point.)

::: figure fig:ret-ball {fig=p9-09-ball-through-the-funnel width=1}
A molecule on its way, from left to right, in four pictures: light, slope, funnel, and two valleys. A sketch. The shares are those of the eye, 65 and 35 of a hundred.
:::

That explains two things at once.

*Speed.* No photon has to be sent out, and no barrier has to be passed. The molecule runs down a slope and through a hole. That is over after a few swings.

*Yield.* Below the hole the molecule is on the pass between the valleys. Some of the molecules go on to the straight form, the others go back. If the pass were flat and the molecule came to a stop there, you would expect a coin: one half and one half. The dye of the eye does better, 65 against 35. It arrives with speed, and the speed points the right way. Its small twist in the dark gives the start a direction.

How do we know that there is such a point in the dye of the eye? Nobody has a photograph of it. In 2010 a team followed the turn with flashes shorter than 20 fs. First the glow of the falling molecule was lost, as it must be when the gap between the surfaces closes. Then the absorption of the product appeared. Calculations with a true touch of the surfaces gave the same traces [@polli2010]. The authors call it the strongest evidence until then, and not a proof.

## Where an old rule fails {#sec:ret-old-rule}

Volume Q1 has a rule that carries most of chemistry: the electrons are fast and the nuclei are slow, so at each place of the nuclei the electrons have settled (@def:ion-born-oppenheimer). Every surface of energy in this book stands on that rule. How good is it here?

It is good as long as the electrons have time to follow. The time that they need is about $h$ divided by the gap to the next state.

::: figure fig:ret-old-rule {fig=p9-09-where-the-old-rule-fails width=1}
The time $h/\Delta E$ that the electrons need, against the gap $\Delta E$. The grey stripe is a swing of a bond, 10 to 30 fs. On the left the electrons are too slow to follow the nuclei. Computed.
:::

For a gap of 275 kJ/mol this time is 1.5 fs, much shorter than any swing of the nuclei. For a gap of 11 kJ/mol it is 36 fs, longer than a swing. And where the surfaces touch, the gap is zero and the time has no end. There the electrons cannot settle. So "on which surface is the molecule?" has no sharp answer for some femtoseconds. It is on both, with shares, until the surfaces have moved apart again.

The rule does not break everywhere, only near this place. Far away on the left and on the right you may trust it as before. But the place where it breaks is the one that decides.
