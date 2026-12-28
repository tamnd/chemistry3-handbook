---
title: Places as shares
---

A record in a database has no picture in it. It has six numbers for the box and a short list of places. For salt the list has only two lines. From these few numbers you can draw the crystal, find the neighbours of each ion and compute all distances. You need one good idea for the places.

## From 0 to 1 {#sec:cub-from-zero-to-one}

::: definition def:cub-fractional (Fractional coordinates) {lean="none: a definition, with nothing to prove"}
Begin at one corner of the cell. The **fractional coordinates** $x$, $y$, $z$ of an atom tell how far you go along the edges $a$, $b$ and $c$ to reach it, each as a share of the length of this edge. The corner itself is $(0, 0, 0)$, and the middle of the cell is $(\tfrac12, \tfrac12, \tfrac12)$.
:::

A share has no unit. This is its strength: the numbers stay true when the crystal gets warm and the box grows a little, and they stay the same for all solids that have the same pattern. Salt and silver chloride differ in $a$. They have the same list.

::: figure fig:cub-shares {fig=m2-01-shares-of-an-edge width=1}
Three walks to the same point $(\tfrac12, \tfrac12, 0)$. First half of $a$ and then half of $b$, or the other way round, or straight across. The order does not matter.
:::

Two rules make the lists short.

**A whole step changes nothing.** The places $(0, 0, 0)$ and $(1, 0, 0)$ are the same kind of place, one cell further on. So we add or take away whole numbers until each coordinate lies from 0 up to 1, with the 1 left out. The eight corners of a cell have one entry, $(0, 0, 0)$, and this is the count by shares again: eight eighths.

**You may begin anywhere.** Add the same three numbers to all places of the list, and you have the same crystal with another corner. In one book chloride sits at $(0, 0, 0)$, in the next one it is sodium. Both are right.

::: figure fig:cub-coordinates {fig=m2-01-coordinates-of-salt width=1}
The eight ions of the cube of salt, in full colour. The pale balls are copies of them. The four rows are the four points of the lattice F. In each row sodium has the $x$ of its chloride plus $\tfrac12$, and a 1 becomes a 0. This is the pair of the last section, written in numbers.
:::

## Distances from a list {#sec:cub-distances}

In a cube the way from one place to another is made of three pieces at right angles. If the shares differ by $\Delta x$, $\Delta y$ and $\Delta z$, Pythagoras in space gives
$$ r = a\sqrt{(\Delta x)^2 + (\Delta y)^2 + (\Delta z)^2}. $$ {#eq:cub-length}

There is one trap. The nearest neighbour is often in the next cell. A sodium ion at $(\tfrac34, 0, 0)$ is not three quarters of an edge away from a chloride at $(0, 0, 0)$. There is another chloride at $(1, 0, 0)$, and this one is only a quarter away. So bring each difference to a number between $-\tfrac12$ and $\tfrac12$ first, by adding or taking away 1.

::: example ex:cub-caesium (One ion in a cage of eight)
**Caesium chloride.** *The cell of CsCl is a cube of 412.3 pm [@cod9008789]. Chloride sits at $(0, 0, 0)$ and caesium at $(\tfrac12, \tfrac12, \tfrac12)$. How far are the two apart, how many neighbours has each of them, and how many formula units has the cell?*

*Solution.* All three differences are $\tfrac12$. With $a = \qty{412.3}{pm}$ the distance is
$$ r = a\sqrt{\tfrac14 + \tfrac14 + \tfrac14} = \frac{\sqrt{3}}{2}\,a = \qty{357.1}{pm}, $$
half of the diagonal through the inside of the cube. The differences can be $+\tfrac12$ or $-\tfrac12$, each on its own. This gives $2 \times 2 \times 2 = 8$ chloride ions around a caesium ion, one in each corner. Around a chloride ion there are 8 caesium ions, for the difference is the same seen from the other end.

The list has two lines, one Cs⁺ and one Cl⁻. So the cell holds one formula unit.

*Check.* The next distance is one edge, 412.3 pm, between two ions of the same kind. It is longer than 357.1 pm, so the eight are really the nearest.
:::

::: figure fig:cub-caesium {fig=m2-01-caesium-chloride-cell width=1}
The cell of CsCl with a ruler on the half diagonal. The box has an ion in its centre, and still its lattice is P and not I: the ion in the centre is another one than those at the corners. Balls are small, to show places. Record 9008789.
:::

Read the caption once more. "Something sits in the centre" is not the same as "the lattice is body-centred". For the lattice I, the step from the corner to the centre must bring the crystal onto itself. In CsCl it would put caesium on chloride.

For salt the same sum gives a small table. Begin at a chloride ion at $(0, 0, 0)$ in a cube of 564.01 pm.

| Difference | How many | Ion | Distance, pm |
| ---------------- | --------- | --------- | ------------ |
| $(\tfrac12, 0, 0)$ and all like it | 6 | Na⁺ | 282.0 |
| $(\tfrac12, \tfrac12, 0)$ and all like it | 12 | Cl⁻ | 398.8 |
| $(\tfrac12, \tfrac12, \tfrac12)$ and all like it | 8 | Na⁺ | 488.4 |

"All like it" means every order of the three numbers and every choice of signs. The first line has 3 places for the $\tfrac12$ and 2 signs, so $3 \times 2 = 6$. The second has 3 places for the 0 and $2 \times 2$ signs, so 12. This is the beginning of the long sum of pulls and pushes that you met in I1 (@def:cyc-madelung-constant). A record gives you every term of it.

::: check chk:places-as-shares
1. @fig:cub-check-cell shows three cells, A, B and C, and a list of four places. Which cell belongs to the list?
2. Where is the middle of the cell $(\tfrac12, \tfrac12, \tfrac12)$ after you moved the corner by $(\tfrac12, 0, 0)$?
3. In a cube with $a = 400$ pm two atoms have the places $(0.1, 0, 0)$ and $(0.9, 0, 0)$. How far are they apart?
:::

::: figure fig:cub-check-cell {fig=m2-01-check-which-cell width=1}
For the check question 1. The list has atoms of one kind at $(0, 0, 0)$, $(\tfrac12, \tfrac12, 0)$, $(\tfrac12, 0, \tfrac12)$ and $(0, \tfrac12, \tfrac12)$. All balls on the walls are drawn.
:::
