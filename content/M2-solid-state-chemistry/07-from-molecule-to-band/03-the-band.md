---
title: The band
---

The ladder has two ends that do not move, and between them there is a rung for each atom. Nobody writes 10²⁰ numbers on a page. We need a way to talk about all of them at once, and for this we need a name for each rung.

## A number for each wave {#sec:rtb-number-for-each-wave}

In the ring a level had the number $j$, and $j$ said how many full waves fit around the ring. This is a good name for a small ring and a poor one for a wire. "Wave number 37 million" tells you nothing until you know how long the wire is.

What does an atom inside the wire notice of the wave? Only how much the wave changes from here to the next atom. If a full wave takes ten atoms, the wave turns by 36° at each step. So take *this* as the name. Write the turn from one atom to the next as $ka$, where $a$ is the distance of the neighbours. Then $k$ is the turn of the wave for each length along the chain.

::: figure fig:rtb-waves {fig=m2-07-waves-on-a-chain width=1 interactive=waves-on-a-chain}
Three orbitals of a long chain. The thin line is the wave, and each atom takes its value from the wave at its place. In the moving picture you turn $k$ from one end to the other.
:::

Go through @fig:rtb-waves from top to bottom.

- $k = 0$. The wave does not turn at all. Every atom has the same sign, and each link binds.
- $k = \pi/2a$. The wave turns by 90° at each step, so a full wave takes four atoms. Every second atom gets a zero. No link does anything, because one of its two ends is always empty.
- $k = \pi/a$. The wave turns by 180° at each step, so each neighbour is turned over. There is a node in the middle of every link, and each link pushes apart.

So $k$ counts nodes. The larger $k$ is, the more nodes the orbital has, and the higher it lies. You know this from the particle in a box and from benzene, and nothing about it is new. Hoffmann told it to chemists in the same words: $k$ is a label, and it counts nodes [@hoffmann1988].

What comes after $\pi/a$? Try a turn of 270° at each step. From one atom to the next it looks the same as 90° to the other side. No atom can tell the two apart, for the wave has no meaning *between* the atoms of our model. So all orbitals of the chain have a $k$ between $-\pi/a$ and $\pi/a$. As a wave to the left has the same energy as a wave to the right, we draw only the half from 0 to $\pi/a$.

::: informal (What $k$ is not)
$k$ is no place. If a drawing has $k$ on the axis to the right, the left end is not "the left end of the wire". Each point of the drawing is one orbital, and each of these orbitals runs through the *whole* chain.
:::

## One formula for the whole ladder {#sec:rtb-one-formula}

Now put the new name into the old rule. The turn from atom to atom was $2\pi j/N$ in the ring, and now we call it $ka$.

$$ E(k) = \alpha + 2\beta\cos ka $$ {#eq:rtb-band}

@fig:rtb-band-over-k shows the curve. It starts at the bottom with $\alpha + 2\beta$, climbs through $\alpha$ in the middle and ends at the top with $\alpha - 2\beta$.

::: figure fig:rtb-band-over-k {fig=m2-07-band-over-k width=1}
The band of a chain. Each point of the curve is one orbital. Three of them are drawn beside it.
:::

::: definition def:rtb-band (Energy band) {concept=energy-band lean="none: a definition of a word, with nothing to prove"}
An **energy band** is the set of all levels that one kind of orbital makes when it sits on every atom, or on every cell, of a solid. Its **width** $W$ is the distance from the lowest of these levels to the highest.
:::

For the chain with one s orbital on each atom the width can be read from the formula:
$$ W = 4|\beta|. $$ {#eq:rtb-width}

There is no $N$ in it. The number of atoms sets how many levels are in the band, and the link sets how far apart its ends are. *How many* and *how wide* are two questions with two answers.

The line in the drawing looks solid. It is not. It is a row of points, one for each wave that fits the chain, and only our pencil makes it a line. How close are the points?

::: example ex:rtb-step (Ten million levels)
*A model chain has ten million atoms and a link of $\beta = -2.0$ eV. How far is one level from the next?*

*The band.* $W = 4 \cdot 2.0 = 8.0$ eV.

*The mean step.* Ten million levels share 8.0 eV, so the mean step is $8.0 \times 10^{-7}$ eV.

*The largest step.* In the middle of the band the curve is steepest. An open chain has $ka$ in steps of $\pi/N$, and the slope there is $2|\beta|$. So the step is $4.0 \cdot \pi/10^7 = 1.3 \times 10^{-6}$ eV.

*Compare.* At 300 K the thermal energy $k_\mathrm{B}T$ is 0.026 eV, 20,000 times more than the largest step. If you could give an electron at the edge of the filled levels a push, it would find the next free rung at once.

*Back.* With the distance of copper, 256 pm, this chain would be 2.6 mm long. The steps are not zero. They are small against everything else that goes on in the wire.
:::

There is the answer to the question on the first page. The ladder exists, and each rung is sharp. You can draw *any one* of them: choose its $k$, set the signs, and compute its height. What you cannot draw is all of them side by side, and nobody needs to.

::: check chk:rtb-count-nodes
::: figure fig:rtb-check-nodes {fig=m2-07-check-count-nodes width=1}
Four orbitals of a chain with eight atoms, drawn with their signs only.
:::

1. Which one has the highest energy, and which one the lowest?
2. Put the other two in order.
3. Row c repeats after four atoms. Which $k$ does it have?
:::

## Some bands run down {#sec:rtb-s-and-p}

Is the bottom of a band always at $k = 0$? Put another orbital on the atoms and see. Take p orbitals that point along the chain. Each one has a plus end and a minus end.

At $k = 0$ every atom has the same orbital as its neighbour. So all the plus ends point to the right, and each plus end meets the *minus* end of the next atom. All links push apart, and this is the top of the band. At $k = \pi/a$ each second orbital is turned over. Now plus meets plus and minus meets minus, and all links bind. This is the bottom (@fig:rtb-s-and-p).

::: figure fig:rtb-s-and-p {fig=m2-07-s-up-p-down width=1}
A band of s orbitals runs up with $k$, and a band of p orbitals along the chain runs down. The orbitals at both ends show why. Model.
:::

So there is no rule "small $k$, low energy". The rule is older than bands, and it is the one you had from the start: *like signs across a link bind.* When you see a printed curve that runs down, ask which orbital it is made of and what its neighbours do.

## What makes a band wide {#sec:rtb-width}

$W = 4|\beta|$, so the question "how wide?" is the question "how strong is the link?". And the link depends on how far the orbitals reach into each other.

::: figure fig:rtb-distance {fig=m2-07-width-and-distance width=1}
The same chain at different distances. Far apart all atoms have the one energy $\alpha$. As they come closer, the band opens. Model: the link falls by the factor e for each 60 pm.
:::

Read @fig:rtb-distance from right to left. Far apart there is no link, and all levels lie on one line. This is a gas. Bring the atoms closer and the band opens like the mouth of a trumpet. Three things follow.

- *The same atoms, closer together, make a wider band.* Hoffmann computed chains of hydrogen atoms at 3, 2 and 1 Å, that is, at 300, 200 and 100 pm. The closer the atoms, the wider the band [@hoffmann1988].
- *Orbitals that reach far make wide bands.* The outer s and p orbitals of a metal overlap a lot. Inner orbitals stay small, so the 1s orbitals of the copper atoms in a wire make a band that is practically one line. They have 10²⁰ levels too, all at the same height.
- *A narrow band means an electron that hardly gets away.* A weak link means that an electron stays long at one atom before it goes to the next. What this does to a crystal is a matter for Chapter 8.

A last word on why all this works. You may ask who allows an electron in a crystal to have a wave with a $k$ at all, since a real nucleus pulls much harder than a letter $\alpha$. The answer is a theorem of Felix Bloch from the physics of solids: in anything that repeats, the orbitals can be chosen as such waves, and only the shape *inside* one step is special to the substance. We use it and leave its proof to the physicists.
