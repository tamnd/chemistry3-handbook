---
title: Turn or break
---

Imagine a class that has to change its order. In one case the teacher says "everybody turn to the window". In the other case she says "everybody find a new seat, and sit next to people you do not know". Which one is done in a second?

Solids know both ways. The way decides nearly everything else: the speed, the new volume, the powder pattern, and even whether you can stop the change.

::: figure fig:flp-turn-or-break {fig=m2-14-turn-or-break width=1 interactive=turn-or-break}
Two changes in a flat model. Above, all squares turn, and no link between them opens. Below, a net with four neighbours for each atom is taken apart, and a net with three neighbours is built from its atoms. In the moving figure you go through both in four steps.
:::

## Everything turns, nothing breaks {#sec:flp-turn}

Quartz is a net of tetrahedra. Each silicon atom sits between four oxygen atoms, and each oxygen atom links two tetrahedra (@sec:hol-silica). Such a net has stiff parts and soft joints. The tetrahedra keep their shape. The angle at the oxygen atom between two of them can change with much less effort.

So the net can *lean*. In the cold it does. At room temperature each tetrahedron is turned by 16 degrees out of its straight position. When you heat the crystal, it straightens up, first slowly and then fast. At 565 °C it is still turned by 8 degrees. At 575 °C it stands straight (@fig:flp-quartz-turns).

::: figure fig:flp-quartz-turns {fig=m2-14-quartz-turns width=1 interactive=quartz-turns}
Quartz seen along its main axis, drawn from measured places [@codkihara2026]. Dark tetrahedra lie higher than pale ones. In the moving figure the places between two measured temperatures are put on a straight line.
:::

How far does an atom travel in all this? From room temperature to the hot form an oxygen atom moves by about 40 pm and a silicon atom by about 15 pm. The bond between them is 161 pm long. So everybody shifts a little and keeps the same neighbours.

::: definition def:flp-displacive (Displacive transition) {concept=displacive-transition lean="none: a definition of a word, with nothing to prove"}
A change from one form of a solid into another is a **displacive transition** when each atom keeps its neighbours and moves by less than the length of a bond.
:::

What *does* change is the symmetry. The cold crystal looks the same after a third of a turn about the main axis. The hot one looks the same after a sixth. Look at the wide ring in the middle of each picture and turn it in your mind by 60 degrees. In the hot form it fits. (Only the shades change places, because each turn goes with a step up along the axis, as in every screw, @def:rpt-screw.) In the cold form a tetrahedron that leans to the left would have to lie on one that leans to the right.

::: example ex:flp-quartz-step (A plate made of quartz only)
*Quartz grows in length by 0.45 percent at 573 °C [@wikipediaquartzinversion2026]. Take a plate of 20 cm that is quartz only. How much wider does it get, and what does its volume do?*

*Length.* $0.0045 \times 200$ mm = 0.9 mm.

*Volume.* All three directions grow, so $1.0045^3 = 1.0136$. The volume grows by about 1.4 percent, three times the change in length.

*Back.* Is 0.9 mm much? You see it with the eye, on a ruler. A stiff material that has to follow it within a few degrees has only two ways: it bends or it breaks. A fired plate does not bend.
:::

Now you know the ping. On the way down each grain of quartz takes back this growth. The rim of the plate cools first, and there the grains are already small while they are still large in the middle. One part pulls on the other.

::: example ex:flp-quartz-cells (The same from the cells)
*The cell of quartz has $a = 491.4$ pm and $c = 540.5$ pm at 25 °C, and $a = 499.7$ pm and $c = 545.7$ pm at 575 °C [@codkihara2026]. By how much does the volume grow?*

*One cell.* The base is a rhombus with angles of 60 and 120 degrees, so $V = \frac{\sqrt3}{2}a^2c$. This gives $113.0\times10^6$ pm³ in the cold and $118.0\times10^6$ pm³ in the heat.

*Compare.* $118.0/113.0 = 1.044$. The cell grows by 4.4 percent.

*Back.* Why so much more than 1.4 percent? Because the example before counted only the last part. The tetrahedra straighten up all the way from room temperature on, and the cell grows with them. Only the end of it comes in a hurry. In these records the volume grows by 0.6 percent from 565 °C to 575 °C, and by 1.8 percent from 500 °C to 575 °C.
:::

After the change something odd happens, or rather nothing. The hot form stops growing (left part of @fig:flp-volume). The tetrahedra stand straight, so there is no lean left that could open.

::: figure fig:flp-volume {fig=m2-14-volume-against-temperature width=1}
Volume against temperature, the cold quartz and the white tin put at 100 percent. The points of quartz are measured [@codkihara2026]. For tin each form has one measured cell [@cod9012005; @cod9008568], and its own small growth with heat is left out.
:::

## Everything breaks, all is new {#sec:flp-break}

Look at the right part of the same figure. Tin changes from white to grey below 13 °C, and it needs 26 percent more room. A net that only leans cannot do that. Here the atoms get new neighbours. In white tin each atom has four near neighbours and two that are only a little farther. In grey tin it has four, at the corners of a tetrahedron, as in diamond (@sec:sil-two-tins).

::: definition def:flp-reconstructive (Reconstructive transition) {concept=reconstructive-transition lean="none: a definition of a word, with nothing to prove"}
A change from one form of a solid into another is a **reconstructive transition** when bonds break and atoms get new neighbours.
:::

Diamond to graphite is of this kind, and so is quartz to tridymite. Both have the same tetrahedra, but the rings are linked in another way, and you cannot get from one to the other by leaning. You have to cut.

Two men who worked on metals, Charles Frank and Jack Christian, found names that stay in the head. A change of the first kind is *military*: all atoms march together in step. One of the second kind is *civilian*: each atom goes when it can [@wikipediadiffusionless2026].

## What a pattern shows {#sec:flp-pattern}

How do you know from outside which kind it was? Take a powder pattern before and after.

After a turn, most lines stay close to where they were, because most distances changed only a little. But a line can *split*. Take barium titanate, whose cell is a cube above 120 °C and gets longer along one edge below it. In the cube the planes (200), (020) and (002) have one distance, $a/2$, and give one line. After the change (002) has the distance $c/2$, and this is another number.

::: figure fig:flp-splits {fig=m2-14-line-splits-in-two width=1}
One line of barium titanate, computed from the cells in [@wikipediabariumtitanate2026] for a wavelength of 154.06 pm. In the cube $a = 401.0$ pm. At 25 °C $a = 399.3$ pm and $c = 403.7$ pm. The width of the lines is our choice.
:::

Why is one part twice as high? In a powder the grains lie in all directions. Two of the three faces, (200) and (020), kept a common distance, and one has its own. So two thirds of the light goes to one side and one third to the other. (The cell itself hardly grew. Its volume in the cold is less than 0.2 percent smaller. The change is in the shape.)

After a break, the old lines go and other lines come at other places. And while the change is on its way, you see both patterns, one on top of the other. That is a mixture of two solids (@sec:pdr-two-in-one).

## Why one is quick {#sec:flp-speed}

Now to your sentence from the start of the chapter. Why does one change need less than a microsecond and the other one a year?

In the first kind each atom pushes its neighbour over. The new form can run through the grain like a sound. Sound runs through such a solid with something like 5000 m/s, so for a grain of 1 mm this takes 0.2 microseconds. That is our estimate of the shortest time, not a measurement. In a real grain another thing is slower. Turning quartz over needs heat, and heat needs some tenths of a second to come into the grain. And still, all this is over before you can say "quartz".

In the second kind there is a mountain in the way. To get a new neighbour, an atom must first let go of an old one, and this costs energy before anything comes back. The new form has to begin somewhere, with a piece so small that its surface costs more than its inside brings (@sec:ice-small-start). Then it grows, atom after atom. So the time depends on the temperature, on a seed, on foreign atoms, on scratches. It has no fixed value at all.

::: figure fig:flp-speed {fig=m2-14-fast-and-slow width=1}
Six times on a line of powers of ten. The three upper ones are our estimates for a wave of sound and for heat. Tin with a seed is from [@illes2020], pure tin without one from [@wikipediatinpest2026]. The last points are the ages of diamonds [@wikipediadiamond2026], which have *not* changed yet.
:::

This gives you a tool. *Can you freeze it in?* Cool a hot solid quickly. A change that needs seconds or hours has no time, and the hot form comes down with you. This is how white tin, diamond and tridymite wait on a shelf. A change of the first kind does not let you do this so easily. Nobody has a pure piece of hot quartz on the shelf. (With foreign atoms there is a trick, and @sec:flp-tough lives on it.)

Do changes of the first kind always come on time? Not to the degree. The first small piece of the new form sits in a crystal of the old one that does not fit to it, and the strain costs energy. So such a change can come a little late on the way up, and a little late on the way down as well.

## One formula and both kinds {#sec:flp-silica}

Silica has everything in one family (@fig:flp-silica). Go across in the figure, and a net only leans. Go up or down, and it is built anew.

::: figure fig:flp-silica {fig=m2-14-silica-family width=1}
The three silicas that you know at the pressure of air, each with a cold and a hot form. Temperatures from [@wikipediaquartzinversion2026; @wikipediatridymite2026; @wikipediacristobalite2026].
:::

What does the hot quartz do at 870 °C, where tridymite takes over? Mostly nothing. It gets hotter and stays quartz. Pure quartz usually skips tridymite altogether [@wikipediatridymite2026]. And cristobalite, once it is there, does not go back to quartz when it cools. It has no time to rebuild. But at about 250 °C it leans, quickly, and becomes smaller by some percent. *This* step it cannot skip [@wikipediacristobalite2026]. A potter who has cristobalite in her clay has a second dangerous temperature.

::: check chk:flp-which-kind
::: figure fig:flp-check-kind {fig=m2-14-check-which-kind width=1}
Three changes of three made-up solids, on heating.
:::

1. Of which kind is each change in @fig:flp-check-kind? Which fact told you?
2. Somebody says: "M grows by 2 percent only, so it must be a turn." What do you answer?
3. You need a piece of the hot form of one of the three at room temperature. With which ones can you hope?
4. Go back to the class at the start of this section. Which order is the turn?
:::
