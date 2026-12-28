---
title: Stacking Oranges
---

::: figure fig:ccp-opening-pile-of-oranges {fig=m2-03-opening-pile-of-oranges width=1}
A pile of oranges on a stall, drawn by us. Each orange of an upper layer sits in the hollow between those below. Could another pile put more of them into the same space?
:::

A sailor asked how many cannonballs are in a pile. It was Sir Walter Raleigh, around 1587, and he asked a mathematician of his expedition, Thomas Harriot [@wikipediaclosepacking2026]. That question is easy. You count one layer, then the next, and add.

Harriot went on thinking about piles. In 1606 he exchanged letters with Johannes Kepler, and in 1611 Kepler wrote a small book on the snowflake, as a present for the new year. In it stands another question. It is not how many balls lie in *this* pile, but whether *any* pile can hold more in the same space [@wikipediakeplerconjecture2026].

Kepler said no. The pile of the cannonballs is the best one, and nothing is denser. Everybody who sells oranges agrees (@fig:ccp-opening-pile-of-oranges).

He gave no proof. The proof came in 1998, almost four hundred years later. It was so long that the referees gave up after years and said they were "99 percent certain". A computer has checked it since then, line by line, down to the rules of logic. It was ready with that on 10 August 2014 [@wikipediakeplerconjecture2026; @hales2017].

What has this to do with chemistry? Put an atom in place of the orange. A piece of copper is a pile of equal balls. So is a piece of magnesium, and yet the two piles differ. To see where, you must look at the *third* layer.

::: figure fig:ccp-three-views-copper {fig=m2-03-three-views-copper width=1}
Copper in three views. What you see: a wire. The particles: balls in layers, drawn so that they touch. The symbols: the cell with its edge of 361.5 pm, and the name $Fm\bar 3m$. The cell is from a record at room temperature [@cod5000216].
:::

This chapter treats atoms as hard balls. They are not. But the wrong picture has a use: it needs one single number for each metal, the radius, and it says how heavy a cubic centimetre is. We will test it with 23 metals.

## Goals

After this chapter you can:

- compute which share of a box is filled by balls, for four ways to lay them;
- build two stacks from the same layers, and find the cube in one of them;
- say why both are equally dense;
- take the radius of a metal atom from a cell, and a density from a radius;
- read a stack of any length as a row of letters, and say what each layer sees around it;
- say what is proved about piles, what is measured, and which famous number has no sharp meaning.

## Are you ready?

1. The edge of a cube is $a$. How long is the diagonal of a face, and how long is the diagonal through the middle of the cube?
2. How many atoms belong to a cell with an atom at each corner and one in the middle of each face?
3. A cell of iron is a cube of 286.6 pm with two atoms. One mole of iron weighs 55.85 g. How dense is iron?
4. An equal-sided triangle has the side $d$. What is its area?

The answers: $\sqrt2\,a$ and $\sqrt3\,a$. It is $8\cdot\frac18 + 6\cdot\frac12 = 4$. It is 7.88 g/cm³. And $\frac{\sqrt3}{4}d^2$. If one of them did not come, read its box.

> **What belongs to a cell.** An atom at a corner belongs to eight cells, one on an edge to four, one in a face to two. So count $\frac18$, $\frac14$, $\frac12$, and 1 for an atom inside.

> **Density from a cell.** The mass in the cell divided by its volume: $\varrho = Z_\mathrm{f}M/(N_\mathrm{A}V)$. If you count $V$ in pm³ and $M$ in g/mol, take $6.022\times10^{-7}$ for $N_\mathrm{A}$, and the density comes out in g/cm³.

> **Two diagonals.** The face of a cube is a square, so its diagonal is $\sqrt2\,a$. The space diagonal is the long side of a triangle with the sides $a$ and $\sqrt2\,a$. So it is $\sqrt{a^2+2a^2}=\sqrt3\,a$.

> **Six around one.** On a table one coin has room for six others of its size around it. In a metal each atom has six neighbours in its layer, three above and three below. S14 laid these layers with coins (@sec:met-twelve).

## Predict

Fill a cup with table salt, up to the rim. Which share of the cup is air?

- a tenth
- a quarter
- nearly a half

Write down one of the three and why you think so. In @sec:ccp-lab-expect you compare it with a computation, and with your own cup if you like.
