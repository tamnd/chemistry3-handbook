---
title: A step that repeats
---

Look at a brick wall, at wrapping paper, at the tiles in a bathroom. Something comes back, again and again. What is it that comes back, and what is the rule? These are two questions, and most of the trouble in this chapter comes from mixing them.

## Look at a wall {#sec:wlp-look}

::: figure fig:wlp-walls {fig=f7-13-walls-and-floors width=1}
Eight patterns that you can meet on one walk through a town. Each of them goes on beyond its frame.
:::

Choose one brick in the first picture of @fig:wlp-walls. Now look for a second one that sits in the wall *in the same way*: the same neighbours, in the same directions, at the same distances. Draw an arrow from the first brick to the second. This arrow is a [step]{.idx} of the pattern. Push the whole wall along it, and each brick lands on a brick. In front of an endless wall nobody could tell that you did something.

So a step is a move, in the sense of Chapter 1 (@def:kal-move). But it is a move of a new sort. A turn keeps a point at its place, and a mirror keeps a line. A step keeps nothing. Each point goes somewhere else. No molecule has such a move, because it has an end. You would push it out of its own outline.

A real wall has an end too, and so has a crystal. When we say "the wall covers itself", we speak of the pattern that goes on for ever. For a crystal this is a small lie. In a grain of salt of half a millimetre the pattern comes back about a million times along each edge, and the atoms near the surface are few beside those inside.

Is each arrow between two equal things a step? No, and this is where the eye goes wrong. The whole pattern must fit after the push, and the push may not turn it. In a honeycomb each corner looks like the next one, and still the arrow from one corner to the next is no step. Try it with a copy on thin paper, or in @fig:wlp-find-step.

::: figure fig:wlp-find-step {fig=f7-13-find-the-step width=1 interactive=find-the-step}
A net of hexagons, as in a honeycomb, and a copy of it in blue. Slide the copy until all of it fits. The arrow from a corner to its neighbour does not do it.
:::

## Two steps make all the others {#sec:wlp-two-steps}

If one step fits, the double step fits too, and so does the step back. If two steps in different directions fit, then one after the other fits as well. So from two steps you get endlessly many:
$$ m\,\mathbf a + n\,\mathbf b, \qquad m, n \text{ whole numbers, also below zero.} $$ {#eq:wlp-steps}

::: definition def:wlp-lattice (The lattice of a pattern) {lean="none: a definition"}
Take all steps that bring an endless flat pattern onto itself, and let all of them begin at one point. The points where they end are the **plane lattice** of the pattern. We ask for two things: there are steps in at least two directions, and none of them is shorter than some smallest length.
:::

::: figure fig:wlp-two-steps {fig=f7-13-two-steps-make-all width=1 interactive=two-steps-make-all}
All points that you reach with two chosen steps. Two pairs reach each point of the lattice. The third pair misses half of them.
:::

Play with the three pairs in @fig:wlp-two-steps. Pairs one and two reach every point. Pair three does not. So how do you choose two steps that surely make all the others? Here is a recipe that never fails.

1. Take a shortest step. Call it $\mathbf a$.
2. Among all steps that do not lie along $\mathbf a$, take a shortest one. Call it $\mathbf b$.

Why can no lattice point be missed? Suppose that one were. It lies in some box of the net that $\mathbf a$ and $\mathbf b$ make. Walk back from it by whole steps to the nearest place: what is left is a step $x\,\mathbf a + y\,\mathbf b$, where $x$ and $y$ lie between $-\tfrac12$ and $\tfrac12$. Such a step is short. If $y = 0$, it is at most half as long as $\mathbf a$, but $\mathbf a$ was the shortest of all. If $y$ is not zero, it is shorter than $\tfrac12 a + \tfrac12 b$ or at most $\tfrac12 b$, and in both cases shorter than $\mathbf b$, although it does not lie along $\mathbf a$. That cannot be, because of the choice in line 2. So nothing is left over. Each point is reached.

This way of thinking, "take the shortest one, and then find one that is shorter", will come back in the next section and will do something much larger.

::: figure fig:wlp-many-pairs {fig=f7-13-many-pairs-one-lattice width=1}
One lattice and three pairs of steps. The boxes look different, but each of them has the same area and holds one point of the lattice.
:::

The box between two such steps is a cell of the pattern. Volume S14 said it of a crystal: a small box from which you can build the whole, when you put copies side by side (@def:brg-unit-cell). @fig:wlp-many-pairs shows that the box is *your choice*. The lattice is not. If the second pair is $p\,\mathbf a + q\,\mathbf b$ and $r\,\mathbf a + s\,\mathbf b$, its box has $|ps - qr|$ times the area of the first one. So both pairs make the same lattice when this number is 1. When it is 2, the pair misses every second point.

## The lattice is not the crystal {#sec:wlp-not-atoms}

::: figure fig:wlp-motif {fig=f7-13-motif-or-lattice width=1}
Above: one motif on three lattices. Below: three motifs on one lattice.
:::

Look at the lower row of @fig:wlp-motif. A flag, a leaf and a pair of discs have nothing in common. But the *steps* are the same in all three. Now look at the upper row. Here the flag is always the same, and the steps differ. The thing that is repeated is called the [motif]{.idx}. The rule by which it is repeated is the lattice.

::: proposition prop:wlp-lattice-is-not-the-crystal (Points and what sits on them) {lean="none: it only says the definition again"}
**The lattice is the set of points, the crystal is what sits on it.** You may lay the first point of the lattice anywhere in the pattern, on an atom, beside it, or into an empty place. The steps do not change.
:::

::: misconception mis:wlp-lattice-is-atoms (The lattice is made of atoms)
"The points of the lattice are the atoms." In a picture of copper it looks like this, because there one atom sits on each point. The honeycomb shows the slip (@fig:wlp-error-atoms). Join its corners by their three nearest neighbours. One half of the corners has a neighbour above, the other half has one below. No step leads from the one kind to the other, so the corners of a honeycomb are *no lattice*. They are two atoms on each point of a lattice. Count to be sure: a sheet of carbon with 1000 lattice points holds 2000 atoms. (We know of no study that counted how often this slip happens.)

Our words are part of the trouble. In daily chemistry "the lattice of salt" means the ions themselves, and this handbook has used the word in this way too (@sec:brg-a-box-that-repeats). It does little harm there. In this chapter the word is strict: points, and nothing on them.
:::

::: figure fig:wlp-error-atoms {fig=f7-13-error-lattice-is-atoms width=1}
A honeycomb of carbon atoms. The step from an atom to its neighbour does not fit. The steps between atoms of one kind do.
:::

## Five kinds {#sec:wlp-five-kinds}

Take the shortest step $\mathbf a$ and the next one $\mathbf b$ by the recipe, and turn the arrow of $\mathbf b$ round if the angle $\gamma$ between them is above 90°. How can the two lie? Their lengths can be equal or not. The angle can be 90°, 60° or something between. It cannot be below 60°, because then $\mathbf b - \mathbf a$ would be shorter than $\mathbf b$.

| Lattice | What is special about the two steps | Largest turn of the points |
| ---------------- | ------------------------------------------------ | ------------ |
| oblique | nothing | 2 |
| rectangular | angle 90°, lengths differ | 2 |
| centred | equal lengths, or $\mathbf b$ ends over the middle of $\mathbf a$ | 2 |
| square | angle 90°, equal lengths | 4 |
| hexagonal | angle 60°, equal lengths | 6 |

: The five kinds of plane lattices.

::: figure fig:wlp-five {fig=f7-13-five-plane-lattices width=1}
The five plane lattices with their two shortest steps. The centred one is a rectangle with one more point in its middle.
:::

Each lattice has half turns, even the oblique one, because with each step the step back is there too. Only the last two have more. And here is a warning before you go out and look at floors. The lattice can have more moves than the pattern on it. Put flags on a square lattice (@fig:wlp-motif, upper row, in the middle). The points can turn by 90°, and the flags cannot. It never happens the other way: each turn that fits the pattern also fits its lattice. We need this in the next section, and we show it there.

::: figure fig:wlp-check-lattice {fig=f7-13-check-which-lattice width=1}
For the check: four patterns. Which kind of lattice has each of them?
:::

::: check chk:wlp-lattice
1. Name the lattice of each pattern in @fig:wlp-check-lattice.
2. A chessboard has fields of 5 cm, black and white. How long is its shortest step?
3. The steps $\mathbf a$ and $\mathbf b$ make a lattice. Which of these pairs make the same one: $\mathbf a + \mathbf b$ and $\mathbf b$; $\mathbf a + \mathbf b$ and $\mathbf a - \mathbf b$; $2\mathbf a + \mathbf b$ and $\mathbf a + \mathbf b$?
4. Your friend puts the first lattice point on the middle of a flower. You put it on the tip of a leaf. Which of you has the right lattice?
:::
