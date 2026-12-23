---
title: Rich and Poor Places
---

Look first at vinegar in three views, in @fig:whe-three-views. On the left is the red strip. In the middle are the particles that made it red. On the right is the structure of ethanoic acid beside its anion, and there you can see what is left when the proton has gone: one more lone pair, and a minus sign.

::: figure fig:whe-three-views {fig=o1-03-three-views-vinegar width=1}
Vinegar in three views. In the middle picture there are far too many ions. In real vinegar only one acid molecule in about two hundred has given its proton away.
:::

The right view is made of letters and lines. It says which atoms share pairs, and it does not say that some of these pairs are shared unfairly. This section teaches you to see that. At the end you can take a pencil and colour a molecule: red where it is rich in electrons, blue where it is poor.

## What rich and poor mean {#sec:whe-meaning}

Think of a tiny ball with a positive charge that you move over the surface of a molecule. What pull does it feel? A molecule such as methane has as many positive as negative charges, and at most places the ball feels next to nothing. But over the oxygen of a molecule of water the ball is pulled in, and over a hydrogen of water it is pushed away.

::: definition def:whe-electron-rich (Rich and poor places) {lean="none: a measured property of a surface"}
A place on the surface of a molecule is **electron-rich** when a small positive charge is pulled toward it, and **electron-poor** when the charge is pushed away.
:::

Notice what the definition does not say. It does not say that an atom *has* so and so many electrons. The electrons belong to the whole molecule, and nobody can cut the cloud between two atoms at the one right place. The pull at a point outside the molecule is a real thing, and it can be computed. That is what @fig:whe-eight shows for eight small molecules. The red places are rich, the blue ones are poor, and all eight have the same scale of colours.

::: figure fig:whe-eight {fig=o1-03-eight-molecules-one-scale width=1}
Eight molecules in one scale of colours. Red with a minus sign is rich, blue with a plus sign is poor. The charges on the atoms are calculated with quantum chemistry (B3LYP/def2-TZVPD with the program PySCF) and fitted to the field of the molecule. Nobody measured these colours.
:::

Take your time with this picture. Methane and ethene are pale nearly everywhere. Water, methanol, ammonia and propan-2-one have a strong red side, and it is always the side of oxygen or nitrogen. In chloromethane the red is weaker, and it is spread over a large atom. The hydrogens on oxygen are blue. Hydrogens on carbon are white in methane and pale in ethene, and bluer where a greedy atom pulls at their carbon, as in chloromethane. The two of ethyne are blue as well, and @sec:whe-orbital comes back to them.

Can a map be wrong? It rests on a calculation, and a different method would give somewhat different numbers. There is a check. A molecule with a rich end and a poor end turns in an electric field, and its dipole moment can be measured. For water, ammonia, methanol and chloromethane the calculated moment lies within a tenth of a debye of the measured one [@nelson1967]. So trust the large differences on the map, and do not build on the small ones.

## How to colour a skeleton by hand {#sec:whe-by-hand}

You cannot run a calculation each time you meet a molecule, and you do not have to. Two facts from P1 do most of the work.

The first is *electronegativity*, the pull of an atom on the pairs that it shares. On the scale of Pauling hydrogen has 2.20, carbon 2.55, bromine 2.96, nitrogen 3.04, chlorine 3.16, oxygen 3.44 and fluorine 3.98. The bond C-H, with a difference of 0.35, counts as nearly even. The second fact is where the pairs are that no other atom shares: the *lone pairs*, on nitrogen, oxygen and the halogens. @fig:whe-by-hand uses both.

::: figure fig:whe-by-hand {fig=o1-03-map-by-hand width=1}
Three steps from a structure to a coloured structure, with methanol. The last step asks only for the neighbours of the greedy atom.
:::

::: model mod:whe-colour-by-hand (Colouring by hand) {lean="none: a rule for drawing"}
1. Find the atoms N, O, F, Cl, Br. Each is a rich place.
2. Colour the atoms that are bound to them as poor places, hydrogen most of all.
3. Look for double and triple bonds between carbon atoms, and mark the space above and below them as rich.
4. Leave the rest white.
:::

The word "greedy" in the figure is a joke among chemists, and you should not take it too far. An atom has no wishes. The oxygen nucleus has eight protons and few inner electrons to hide them, so a shared pair has a lower energy when it is nearer to oxygen.

Step 3 needs a word. In ethene, $\ce{CH2=CH2}$, no atom is greedier than its neighbour, and still there is a rich place. The second pair of the double bond is spread above and below the plane of the molecule, far from the nuclei, as @fig:whe-pi shows. A positive charge that comes from above meets this cloud first. On the map of ethene you see it as a pale red field in the middle, with a pale blue rim of hydrogens.

::: figure fig:whe-pi {fig=o1-03-pairs-and-pi width=1}
Two kinds of rich places. On the left the lone pairs of water, on the right the π cloud of ethene, above and below the plane of the atoms.
:::

This pale field is important for the rest of the volume. A whole family of reactions, in Chapter 10, starts there.

## Turn the molecule {#sec:whe-turn}

A drawing on paper has one side, and a molecule has many. @fig:whe-turn shows three molecules from two sides each. Look at chloromethane from the end of carbon, on the side that is turned away from chlorine. The whole end is blue, and a little darker at the three hydrogens. Remember the middle of it. In Chapter 8 a negative ion comes in there, and nowhere else.

::: figure fig:whe-turn {fig=o1-03-rich-and-poor-turn width=1 interactive=rich-and-poor-turn}
Chloromethane, methanol and ethene, each from two sides. A rich place on one side says nothing about the other side. The charges come from the same calculation as before. In the web edition you can turn them.
:::

Now a question on which many students fall. Chloromethane has one C-Cl bond, and tetrachloromethane, $\ce{CCl4}$, has four. Which molecule turns more strongly in an electric field? @fig:whe-dipoles has the measured values. One chlorine gives 1.87 debye, two give 1.60, three give 1.01, and four give nothing.

::: figure fig:whe-dipoles {fig=o1-03-dipoles-of-chloromethanes width=1}
The dipole moments of methane and of the four chloromethanes, measured in the gas [@nelson1967]. The curve goes up at once and then comes down.
:::

Each bond in $\ce{CCl4}$ is as unfair as in chloromethane. But the four pulls point to the four corners of a tetrahedron, and they cancel. The *molecule* has no rich end, and each of its *bonds* still has one. So keep two questions apart. "Is this atom rich or poor?" asks about a place, and you answer it from the neighbours. "Is this molecule polar?" asks about the whole, and you need the shape for it.

This matters at once. The carbon atom of $\ce{CCl4}$ is a poor place although the molecule has no dipole moment. In the next section three chlorine atoms on one carbon show what such a place does to its neighbours.

::: check chk:whe-colour
Work with @fig:whe-check-colour.
1. Colour the five structures by the four steps. Which two of them have a poor hydrogen that is much bluer than the others?
2. Which carbon atom in the second structure is the poorest, and why?
3. In which of the five do you need step 3?
4. A friend colours the carbon atoms of methane blue, for hydrogen has the smaller electronegativity. What did he read wrongly, and does it matter?
5. Dichloromethane has two unfair bonds and a dipole moment of 1.60 debye. Tetrachloromethane has four and a moment of zero. How is that possible?
:::

::: figure fig:whe-check-colour {fig=o1-03-check-colour-it width=1}
Five structures to colour. Take a red pencil and a blue one, or write a minus and a plus.
:::
