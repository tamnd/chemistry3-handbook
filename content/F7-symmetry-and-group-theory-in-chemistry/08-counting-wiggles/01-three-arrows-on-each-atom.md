---
title: Three arrows on each atom
---

How do you count something that never stands still? You do not follow it. You count the numbers that you would need to write down where everything is. A fly in a room needs three numbers: how far from the left wall, how far from the front wall, how high. Each atom needs three as well.

## Nine numbers for water {#sec:wig-three-each}

Put three arrows on each atom of water, along $x$, $y$ and $z$ (@fig:wig-three-arrows). An atom can move a little along each arrow, and any small step is a sum of the three. Three atoms with three arrows make nine. Give me nine numbers, and I know where each atom has gone.

::: figure fig:wig-three-arrows {fig=f7-08-three-arrows-each width=1 interactive=three-arrows-each}
Water with three arrows on each atom. The three patterns of its vibrations, its flight and its tumbling are all made of these nine arrows.
:::

::: definition def:wig-freedom (Degree of freedom of a molecule) {lean="none: a definition, with nothing to prove"}
Each of the numbers that you need to say where all atoms of a molecule are is a **degree of freedom of a molecule**. A molecule with $N$ atoms has $3N$ of them.
:::

The nine are not nine vibrations. Imagine that all three atoms take the same step to the right. The molecule has moved to another place in the room, and no bond has felt anything. No spring pulls it back. The same is true for a step along $y$ and along $z$. Three of the nine are used up by travel.

Now turn the whole molecule a little about an axis. The atoms move, but again no bond gets longer and no angle opens. There are three axes at right angles, and a turn about any other axis is made of small turns about these three. So three more are gone. What stays is $9 - 3 - 3 = 3$, and it is the part in which the molecule changes its shape. Here the bonds pull back, and here is something that can shake.

::: figure fig:wig-sorted {fig=f7-08-travel-turn-and-shake width=1 interactive=travel-turn-and-shake}
The nine ways of water, sorted: three to travel, three to turn and three to shake.
:::

Are the six ways to travel and to turn always six? This deserves a short computation, because for some molecules the answer is no.

::: derivation der:wig-three-n-minus-six (How many ways are left to shake) {lean="none: a sum of a shift and a small turn, asked when it can be zero"}
*A molecule that keeps its shape.* Move it by a small arrow $\mathbf{t}$ and turn it by a small angle about some axis. Let $\boldsymbol{\omega}$ be an arrow along this axis, as long as the angle in radians. The atom at $\mathbf{r}$ then takes the small step
$$ \mathbf{u} = \mathbf{t} + \boldsymbol{\omega} \times \mathbf{r} . $$ {#eq:wig-stiff}
The product with the cross is that of @def:vec-cross: the step stands at right angles to the axis, and it is larger when the atom is farther from it. The formula has six numbers, three in $\mathbf{t}$ and three in $\boldsymbol{\omega}$.

*Can one of the six do nothing?* Then all atoms would have $\mathbf{u} = 0$ although $\mathbf{t}$ and $\boldsymbol{\omega}$ are not both zero. Take two atoms and subtract: $\boldsymbol{\omega} \times (\mathbf{r}_1 - \mathbf{r}_2) = 0$. So $\boldsymbol{\omega}$ must lie along the line from one atom to the other, and this for *each* pair of atoms. If three atoms do not lie on a line, this cannot be. Then all six are real, and there stay
$$ 3N - 6 \ \text{ vibrations.} $$

*A straight molecule.* When all atoms lie on one line, one turn does nothing: the turn about this line. Only five of the six are real, and there stay
$$ 3N - 5 \ \text{ vibrations.} $$
:::

Do not learn $3N - 6$ like a telephone number. Say "all, without travel, without turning", and you will never forget which way a straight molecule goes.

## A straight molecule turns in two ways {#sec:wig-straight}

Hold a pencil between your palms and roll it. Its writing goes round, but its long line stays where it is. An atom is a point for our count, and points on the line have no writing. So for carbon dioxide the turn about its own line is not a movement at all (@fig:wig-straight). Two turns are left, and $9 - 3 - 2 = 4$. Volume F1 found the same four in another way: two stretches and a bend in two directions (@fig:eig-co2-modes).

::: figure fig:wig-straight {fig=f7-08-straight-molecule-turns-twice width=1 interactive=straight-molecule-turns-twice}
Carbon dioxide and its three axes, in blue. In the second drawing the axis points at you, so you see only the blue ring around the carbon atom. The dark arrows are the steps of the oxygen atoms. A dot in a ring is a step toward you, and a cross in a ring is one away from you. Two of the turns move the oxygen atoms. The turn about the line of the molecule moves nothing.
:::

So the number of vibrations depends on the number of atoms and on one question: do they all lie on one line? Nothing else counts. Strong or weak bonds, heavy or light atoms, none of this changes the number.

::: figure fig:wig-by-atoms {fig=f7-08-count-by-atoms width=1}
Eight molecules and their count. Each step to the right takes something away.
:::

::: figure fig:wig-check-how-many {fig=f7-08-check-how-many-shakes width=1}
For the check: how many vibrations has each of these five molecules?
:::

## A vibration belongs to the whole molecule {#sec:wig-whole}

The next idea looks so natural that it has a place of its own here.

::: figure fig:wig-own-band {fig=f7-08-each-bond-its-own-band width=1}
The wrong picture and the right one. On the left each bond of carbon dioxide has a spring and a band of its own. On the right both bonds take part in each of the two patterns.
:::

::: misconception mis:wig-one-bond-one-band (Each bond has its own band)
**The idea:** "Carbon dioxide has two bonds. One of them shakes at the first place, and the other one at the second place."

**What is true:** The two bonds are equal. If they shook each for itself, both would shake at the *same* place. But the measured stretches lie at 1333 and 2349 cm⁻¹, far apart. The bonds share the carbon atom, and what one of them does, the other one feels. The patterns that keep their form are "both together" and "one against the other" (@sec:eig-co2). A band belongs to a pattern of all atoms.

We know of no study that counted this slip. It is easy to make, because tables say "the C=O band" as if a band sat on a bond. For a bond that shakes much faster than its neighbours this way of speaking is good enough (@sec:wig-close-pair).

**A test for yourself.** Water has two equal bonds and two bands of stretching. Which bond has the band at 3657? If you cannot say which one, the question was wrong.
:::

One word to keep in mind: when we say *a vibration* in this chapter, we mean a normal mode (@def:eig-mode). All atoms swing with one frequency and pass their places of rest together. Every other way to shake is a mixture of such patterns, as the muddle on the playground was.

::: check chk:wig-how-many
1. How many vibrations have the five molecules in @fig:wig-check-how-many? Which of them needs the 5?
2. What are the 3N numbers of a single argon atom used for? How many vibrations has it?
3. Nitrogen, $\ce{N2}$, has two atoms. Which formula must you take, and what does the other one give?
4. A friend says: "Ethene has five bonds, so it has five vibrations." How many has it, and what has the friend forgotten?
:::
