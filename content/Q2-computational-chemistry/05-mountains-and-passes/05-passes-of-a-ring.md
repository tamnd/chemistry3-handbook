---
title: The passes of a ring
---

You have read the rules on ammonia and on a surface without atoms. Here is a land with more than one pass, and you know its valleys already. Cyclohexane is a ring of six carbon atoms that is never at rest. At room temperature it flips about a hundred thousand times in a second from one chair to the other (@sec:trn-way-of-the-flip). In Volume O1 the hills of this trip came out of a table. Now we make the table.

## Four shapes, four lists {#sec:sad-four-shapes}

The ring has $3 \times 18 - 6 = 48$ directions. You can hardly call a height $h$ the "one number that matters" here, so symmetry will not do the work for us. But four shapes have a name, and you can build all of them from a kit: the chair, the half-chair, the twist and the boat. Which of them are valleys? Take a guess before you look at @fig:sad-ring-lists.

::: figure fig:sad-ring-lists {fig=q2-05-number-of-imaginary-waves width=1}
The first waves of the four shapes, by B3LYP-D4/def2-SVP. Marks in the shaded part carry the letter i.
:::

| Shape | Waves with an i | What it is | Height, kJ/mol | In the table of O1 |
| --- | ---: | --- | ---: | ---: |
| chair | 0 | valley | 0.0 | 0 |
| half-chair | {{N_HALF}} | pass | {{E_HALF}} | 43 |
| twist | 0 | valley | {{E_TWIST}} | 21 |
| boat | {{N_BOAT}} | pass | {{E_BOAT}} | 25 |

Table: The four shapes of cyclohexane. Heights over the chair, by B3LYP-D4/def2-TZVP at the shapes of B3LYP-D4/def2-SVP, nuclei at rest. Last column: a table from others [@wikipediacyclohexaneconformation2026].

The boat is the surprise. In a kit it looks like a fine molecule, and it stands on a table without help. But its list begins with {{BOAT_I}}i. **The boat is not a shape that the ring has. It is a shape through which the ring goes.**

## From the chair to the twist {#sec:sad-chair-to-twist}

How do you find the half-chair? Press one part of the ring flat, until four neighbours lie in one plane. That is the sketch of the pass, and it comes from your head and not from the program (@sec:sad-where-to-begin). Then the program walks uphill along one direction and downhill along the 47 others.

::: figure fig:sad-chair-to-twist {fig=q2-05-ring-chair-to-twist width=1}
From the chair over the half-chair to the twist, with the shapes that the program found. The red arrows on the half-chair are the motion of its imaginary wave. Only the carbon atoms have arrows.
:::

::: example ex:sad-wrong-start (A start that was a boat)
*Our first program for this ring held one turn angle of the chair at zero, and let a simple force field move all other atoms as it liked. Then the search for a pass began. What went wrong?*

*The number looked good.* A pass was near, and the search would have found one with exactly one imaginary wave.

*The picture did not.* The ring had not four atoms in a plane, but looked like a boat. The force field was free to choose, and under a hard push it had jumped over the hill to the other side. From there the next pass is the boat and not the half-chair.

*The repair.* We turned the bond slowly, from 50° in pieces of 5°, and let the ring settle after each piece. The energy climbed smoothly to 43 kJ/mol, by the force field MMFF94. At −5° the ring was still on the side of the chair. One piece more, and it fell into the boat.

*Compare.* One imaginary wave would have been in both lists. Only a look at the shape showed that it was the wrong gate. Look at your start before you pay for the search.
:::

Now the third proof. We let the half-chair go down on both sides (@fig:sad-ring-profile). One way ends in the chair and the other one in the twist. So this pass belongs to the change "chair to twist", and *not* to the flip "chair to chair".

::: figure fig:sad-ring-profile {fig=q2-05-ring-profile width=1}
The way down from the half-chair, by B3LYP-D4/def2-SVP. Each open circle is a computed shape of the ring. We stopped after {{WAY_STEPS}} steps on each side, shortly before the bottom. The heights are for this small set, so they differ a little from the table.
:::

The axis has a strange unit, Å·u^½^. It comes from the roots of the masses. {{WAY_WORDS}}

## The boat is a pass {#sec:sad-boat}

Of what is the boat a pass? Give it a small push along its imaginary motion. It goes down by only {{BOAT_DEPTH}} kJ/mol and is a twist. Push it the other way, and it is a twist again, the mirror image of the first (@fig:sad-boat).

::: figure fig:sad-boat {fig=q2-05-boat-is-a-pass width=1}
The boat between two twists. The left one and the right one are mirror images. The heights are to scale, by B3LYP-D4/def2-TZVP.
:::

You have seen this before. It is the umbrella again. Two valleys that are mirror images, a shape in the middle that is its own mirror image, and @law:sad-flat gives the pass for nothing. A program that starts with an exact boat and goes only downhill stays a boat. In many a thesis there is a "boat minimum" that comes from this. Nobody had looked at the list.

Why does the twist lie lower? In the boat two bonds of the ring are eclipsed, and two hydrogen atoms meet over the middle. A small turn makes both better (@sec:trn-way-of-the-flip). It does not make them *good*, so the twist is still far above the chair.

And is a valley at this height worth its name? In 1975 four chemists put it to the test. In cyclohexane gas at 800 °C a good part of the rings are twists. They cooled such a gas to −233 °C in one stroke, and the twists were caught [@wikipediacyclohexaneconformation2026]. There was not enough heat to climb back over the half-chair. We know of no boat that was caught in this way, and its list tells you why.

::: example ex:sad-ring (From heights to a clock)
*The table says {{E_HALF}} kJ/mol for the half-chair, {{E_TWIST}} for the twist and {{E_BOAT}} for the boat. How often does the ring leave the chair, and how long does a twist live, at 25 °C?*

*What we may do.* The heights are for nuclei at rest. For a first look take them as $\Delta G^\ddagger$ and count nothing twice. Chapter 6 will do it properly.

*Out of the chair.* The law of Eyring (@eq:pas-eyring) has $k_\mathrm{B}T/h = 6.21\times10^{12}\ \text{s}^{-1}$ in front:
$$ k = 6.21\times10^{12}\ \text{s}^{-1} \times \mathrm e^{-{{E_HALF}}/2.479} = {{K_OUT}}\ \text{s}^{-1}. $$

*Out of the twist, back over the half-chair.* The climb is only ${{E_HALF}} - {{E_TWIST}} = {{BACK}}$ kJ/mol, so $k$ = {{K_BACK}} s⁻¹. A twist lives for about {{T_TWIST}}.

*From twist to twist, over the boat.* The climb is {{BOAT_DEPTH}} kJ/mol. The formula gives {{K_BOAT}} s⁻¹. That is nearly as often as a soft wave swings, so here the word "rate" has lost its meaning. The ring just rolls.

*Compare.* For each visit to the twist the ring forgets from where it came, because it goes over the boats {{ROLLS}} times before it leaves. So half of the visits end in the old chair and half in the new one. The flip is about half as frequent as the first step. The measured number is near $10^5$ per second (@sec:trn-way-of-the-flip), and we are {{FACTOR_WORDS}}.
:::

## A ball with all shapes on it {#sec:sad-ball}

How many passes has the ring? There are 2 chairs, 6 boats and 6 twists. And how do they hang together? Dieter Cremer and John Pople found a way to give each of them a place on one ball [@rihon2025].

::: figure fig:sad-ring-map {fig=q2-05-ring-map width=1}
All shapes of the ring on a ball. The two chairs sit at the poles. On the equator boats and twists take turns. The violet line is the way of @fig:sad-ring-profile, computed point by point and laid on the ball.
:::

How does a ring get such a place? Think of it as a flat hexagon whose atoms go up or down. If they go up and down in turn, you get a chair, and the opposite chair is the same with up and down exchanged. These are the two poles. On the equator the ring has two high ends or a twist, and as you walk around, the high ends wander from atom to atom. A shape is given by two angles, as a town is on the earth.

Now read the trip like a traveller. The ring starts at the north pole. It climbs south to a half-chair, for there is a high wall right around the pole with {{GATES}} low gates in it. It comes down to the equator and is in a twist. Here it can walk around the whole earth over low passes, the boats. At some point it finds a gate in the southern wall, and beyond it lies the other chair.

One look at this map saves many sentences. The flip has no single pass. A drawing with one hill between two chairs is wrong, and so is the idea that the ring goes *through the boat* because the boat stands in the middle of the drawing. It need not touch a boat at all: the twist to which it comes down has a gate to the south as well.

::: misconception mis:sad-boat-in-a-bottle (Chair and boat are the two forms of the ring)
"Cyclohexane has two forms, the chair and the boat." So it stood in many schoolbooks, and with a kit of balls and sticks you get just these two. A kit has no hydrogen atoms that push each other and no electrons that mind being eclipsed. The list of waves is clear: chair and twist are valleys, boat and half-chair are passes (@sec:sad-four-shapes). We looked for no study on how many learners hold this idea. If somebody says "form", ask, "How many waves with an i?"
:::

::: check chk:sad-ring
1. In @fig:sad-check-shapes you see four shapes of an invented ring with seven atoms, with their lowest waves and their heights. Which ones can you find in a flask?
2. Which one is a pass, and which one is neither valley nor pass?
3. What would you do next with the shape that is neither?
4. The ring goes from one chair to the other without touching a boat. Trace this way on @fig:sad-ring-map. How many passes does it cross?
:::

::: figure fig:sad-check-shapes {fig=q2-05-check-order-the-shapes width=1}
Four shapes of an invented ring of seven atoms: the three lowest waves in cm⁻¹ and the height over the lowest shape in kJ/mol.
:::
