---
title: Along the Bond
---

The liquid in many lighters is butane, held in by pressure. In each of its molecules the two halves turn against each other about the bond in the middle. No bond breaks, and the four neighbours of each carbon stay where they are. The shape of the molecule is not the same from one moment to the next.

How would you tell a friend which shape you mean? "The ends are a bit twisted" is not enough. You want to say by how much the bond is turned, in degrees. A drawing from the side is a poor place to read that angle. So move your eye.

## Your eye on the bond {#sec:dep-newman}

Put your eye at one end of the bond, as in @fig:dep-look-along, and look along it. The two carbon atoms of the bond are now one behind the other, and you see only the first. Their other neighbours stand around them like the hands of a clock. Three belong to the carbon in front, and three to the one behind it.

::: figure fig:dep-look-along {fig=f4-06-look-along width=1}
Butane with an eye at the end of the middle bond. From the side you see that the chain is twisted. From the end you see by how much: here by 60°.
:::

The view has one fault. Which of the hands belong to which carbon? They all seem to start at the same place. In 1955 the American chemist Melvin Newman published a notation for this [@newman1955], and it is still in use.

::: definition def:dep-newman (Newman projection) {lean="none: a rule for drawings"}
A **Newman projection** shows a molecule as seen along one of its bonds.

- The front atom is the point where three lines meet.
- The back atom is a circle. Its three lines begin at the rim.
- The turn angle is the angle from a chosen neighbour of the front atom to a chosen neighbour of the back atom. It counts with the clock.
:::

@fig:dep-front-back takes the drawing apart. The front carbon has its three lines from the centre, and they pass over the circle. The back carbon is the circle, as if a coin stood behind the front atom, and its lines come out from behind the coin. In each set of three, the angle between two neighbours is 120° on the paper.

::: figure fig:dep-front-back {fig=f4-06-front-and-back width=1}
Three lines from a point, three lines from a rim, and both together. The turn angle between the two $\ce{CH3}$ groups is 60°.
:::

Some books draw a slanted view first, called a sawhorse. You need no new rule for it. @fig:dep-saw shows that it is one more place for your eye, on the way from the side to the end.

::: figure fig:dep-saw {fig=f4-06-sawhorse-to-circle width=1}
The same butane while your eye moves onto the bond. In the middle drawing the front carbon has nearly reached the centre of the circle.
:::

## Staggered and eclipsed {#sec:dep-staggered}

Start with ethane, because all its hands are equal. In the first position of @fig:dep-ethane the back hydrogens stand in the gaps between the front ones. Chemists call this *staggered*. Turn the back carbon by 60°. Now each back hydrogen is behind a front one, and this is *eclipsed*, like the sun behind the moon. In a drawing we turn the back lines a few degrees more, or you would not see them.

::: figure fig:dep-ethane {fig=f4-06-ethane-side-and-end width=1}
Ethane in two positions, from the side and from the left end. The plain line that points up at the front carbon is the line at twelve o'clock.
:::

You can go from the wedges to the circle without a model. Take the first drawing of @fig:dep-ethane and put your eye at its left end, with your head up. The side of the page that you see now, the reader's side, is then at your right hand. So a full wedge goes to the right half of the circle, and a broken wedge goes to the left half. A plain line goes straight up or straight down.

Do this for both carbons. The left one is in front. Its plain line points up, to twelve o'clock. Its full wedge points down and out of the page, so it goes to four o'clock, and its broken wedge goes to eight. The right carbon is the one at the back. Its plain line points down, to six o'clock, and its wedges go to two and to ten. Six hands, one every 60°: staggered.

For butane the hands are not equal, because one hand at each end is a $\ce{CH3}$ group. Now it matters where the two groups stand, and the positions have names of their own. @fig:dep-names shows them. At 180° the ends are on opposite sides, and this is *anti*. At 60° they are neighbours, and this is *gauche*, the French word for left or awkward. At 0° one end hides the other, and this is *syn*.

::: figure fig:dep-names {fig=f4-06-four-names-of-angle width=1}
Four positions of butane, seen along the middle bond. The two ends are in colour. From 180° on, the same pictures come back with left and right exchanged.
:::

All these are one substance. The bond turns by itself all the time, and no bottle holds only the *anti* form. Chemists call each of the shapes a conformation. Which one the molecules prefer, and what it costs to turn, is the matter of Volume O1, Chapter 5. Here you learn to draw them and to measure them.

## How far apart are the ends? {#sec:dep-ends}

You wrote down a guess in the opening. How much nearer do the ends of butane come when the bond turns? Now you can compute it, and the drawing along the bond does half of the work.

::: example ex:dep-butane-ends (The ends of butane)
Each bond between two carbons is 1.53 Å long, and we take the angle of 109.47° at each carbon. An ångström, 1 Å, is $10^{-10}$ m. We split the way from one end to the other into a part along the middle bond and a part across it, as in @fig:dep-ends.

*Along the bond.* The outer bonds lean away from the middle one. Each reaches $1.53 \times \cos(180° - 109.47°) = 0.51$ Å farther out. So the ends are $0.51 + 1.53 + 0.51 = 2.55$ Å apart along the bond, and turning does not change that.

*Across the bond.* Each end is $1.53 \times \sin(109.47°) = 1.44$ Å away from the line of the middle bond. In the drawing of Newman this is the length of the hands.

*At 0°* both hands point the same way, and nothing is between the ends across the bond. The distance is 2.55 Å.

*At 60°* the two hands and the line between their tips make a triangle with three equal sides. So the ends are 1.44 Å apart across the bond. The two parts are at a right angle:
$$ \sqrt{\qty{2.55}{}^2 + \qty{1.44}{}^2} = \qty{2.93}{}. $$

*At 180°* the hands point in opposite directions, and the ends are $2 \times 1.44 = 2.88$ Å apart across the bond:
$$ \sqrt{\qty{2.55}{}^2 + \qty{2.88}{}^2} = \qty{3.85}{}. $$

The three distances are 2.55 Å, 2.93 Å and 3.85 Å. The shortest is 1.30 Å shorter than the longest, and $1.30 / 3.85 = 0.34$. That is a third.
:::

::: figure fig:dep-ends {fig=f4-06-ends-from-two-views width=1}
The two parts of the distance. The part along the bond is always 2.55 Å. The part across it depends on the turn angle. Lengths are in ångströms.
:::

Did you say a half? Many people think of the chain as something that can fold back on itself. With one bond that turns, it cannot. The two angles of 109.47° hold the ends apart.

@fig:dep-distance has the distance for every angle. The curve is flat at 180° and at 0°. Near these places a small turn changes the distance by almost nothing, and in between, near 80°, the same small turn changes it most.

::: figure fig:dep-distance {fig=f4-06-butane-distance width=1 interactive=butane-turner}
The distance of the end carbons while the back carbon goes round once. The two points with 2.93 Å are the two *gauche* forms, at 60° and at 300°.
:::

These numbers are for an ideal shape. In a real molecule the angles are not all 109.47°, and they open a little when two groups come close. A measured distance may therefore differ from ours in the second decimal. And the circle shows one bond at a time. For a chain with seven carbons you would need four circles, one for each bond that has carbon neighbours on both sides. For such a chain a skeleton with wedges is the better drawing.

::: check chk:along
1. In a Newman projection of butane the front $\ce{CH3}$ is at twelve o'clock and the back one at eight o'clock. What is the turn angle, and is the position staggered or eclipsed?
2. You see butane with a turn angle of 60°, with the clock. A friend looks along the same bond from the other end. Does your friend find 60° with the clock or against it? Try it with two pencils held in one fist.
3. At 120° the ends are 2.50 Å apart across the bond. How far apart are they in space?
4. Draw the *gauche* forms with 60° and with 300°. The distance of the ends is the same in both. Can you turn one drawing so that it lies on the other?
:::
