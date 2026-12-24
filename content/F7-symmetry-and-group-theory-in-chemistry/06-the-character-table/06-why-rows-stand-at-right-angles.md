---
title: Why rows stand at right angles
---

**This page is optional.** Nothing later in the volume needs it. It pays a debt: in @sec:chr-right-angles you checked the right angles for ammonia, and a check is no proof. The proof needs the lemma of the mean, one matrix with free numbers, and patience. If a line stops you, write it out for the pair of ammonia.

## A thing that has two sides {#sec:chr-optional}

Take two rows. Let $\mathsf{D}(R)$ be the matrices of the first one, with $n$ directions, and $\mathsf{D}'(R)$ those of the second one, with $n'$ directions. Take also any matrix $\mathsf{X}$ with $n'$ rows and $n$ columns. Fill it with whatever numbers you like. It takes an arrow of the first kind and makes one of the second kind.

Let each move act on both sides, and take the mean:
$$ \mathsf{M} = \frac{1}{h}\sum_R \mathsf{D}'(R)\,\mathsf{X}\,\mathsf{D}(R)^{-1} . $$ {#eq:chr-two-sided}

::: figure fig:chr-any-matrix {fig=f7-06-optional-any-matrix width=1}
A matrix with free numbers, and its mean over the six moves of ammonia. Between two different rows nothing is left. Between the pair and itself a multiple of the unit matrix is left.
:::

The matrix $\mathsf{X}$ is a thing that you can add, and the moves act on it. So @der:chr-mean-is-fixed holds: no move $Q$ changes $\mathsf{M}$. This says $\mathsf{D}'(Q)\,\mathsf{M}\,\mathsf{D}(Q)^{-1} = \mathsf{M}$, or
$$ \mathsf{D}'(Q)\,\mathsf{M} = \mathsf{M}\,\mathsf{D}(Q) \quad \text{for each move } Q . $$ {#eq:chr-goes-through}

::: derivation der:chr-right-angles (Two different rows stand at right angles) {lean="none: the proof stands on the page; the general theorem is in Math 3.0"}
**What does $\mathsf{M}$ wipe out?** Suppose $\mathsf{M}\mathbf{v} = 0$ for an arrow $\mathbf{v}$ of the first row. Then by @eq:chr-goes-through also $\mathsf{M}\,\mathsf{D}(Q)\mathbf{v} = \mathsf{D}'(Q)\,\mathsf{M}\mathbf{v} = 0$. So the arrows that $\mathsf{M}$ wipes out are carried only into each other. Moves keep right angles, so the arrows at right angles to all of these are carried only into each other, too. That would be a cut into two blocks, and a row cannot be cut. Therefore $\mathsf{M}$ wipes out *all* arrows, or none except zero.

**What does $\mathsf{M}$ reach?** The arrows $\mathsf{M}\mathbf{v}$ are carried into each other too: $\mathsf{D}'(Q)\,\mathsf{M}\mathbf{v} = \mathsf{M}\,(\mathsf{D}(Q)\mathbf{v})$. So they are nothing at all, or they are the whole second row.

**Two cases.** Either $\mathsf{M} = 0$. Or $\mathsf{M}$ loses nothing and reaches everything. In the second case it has a way back, $n' = n$, and $\mathsf{D}'(Q) = \mathsf{M}\,\mathsf{D}(Q)\,\mathsf{M}^{-1}$. Then the two sets differ only in the choice of directions, and they are the same row. So for *different* rows $\mathsf{M} = 0$, for each $\mathsf{X}$.

**A clever $\mathsf{X}$.** Put a single 1 into the row $k$ and the column $l$ of $\mathsf{X}$, and 0 everywhere else. All matrices of this volume are made of turns and mirrors, and these have a simple way back: exchange rows and columns. So the place $i, j$ of $\mathsf{M} = 0$ says
$$ \sum_R D'_{ik}(R)\, D_{jl}(R) = 0 . $$
This is the statement about the lists of @sec:chr-thirty-six: each list of one row stands at a right angle to each list of the other one. Now take $k = i$ and $l = j$, and add over all $i$ and $j$:
$$ \sum_R \chi'(R)\,\chi(R) = 0 . $$
:::

## A row with itself {#sec:chr-with-itself}

Now let both rows be the same, $\mathsf{D}' = \mathsf{D}$. Then @eq:chr-goes-through says that $\mathsf{M}$ can be exchanged with each move. A multiple of the unit matrix can do this, $\mathsf{M} = \lambda\,\mathsf{1}$. Suppose for a moment that nothing else can. Then the number $\lambda$ follows from the diagonal. The diagonal sum of $\mathsf{D}\mathsf{X}\mathsf{D}^{-1}$ is the one of $\mathsf{X}$, so $n\lambda = \operatorname{tr}\mathsf{X}$. With the single 1 at $k, l$ this is 1 for $k = l$, and 0 otherwise. So
$$ \frac{1}{h}\sum_R D_{ik}(R)\,D_{jl}(R) = \frac{1}{n} \quad \text{if } i = j \text{ and } k = l, \qquad 0 \text{ otherwise.} $$ {#eq:chr-great}
For the pair of ammonia the squared length of a list is $6/2 = 3$, as you found. Take $k = i$, $l = j$ and add. Only the $n$ places with $i = j$ bring something, each $1/n$, and
$$ \sum_R \chi(R)^2 = h . $$

**The gap.** We supposed that only multiples of the unit matrix go through all moves. Is this so? Split $\mathsf{M}$ into an even part, which stays when you exchange rows and columns, and an odd part, which gets a minus. For the even part it is true. An even matrix has an arrow that it only makes longer or shorter, by a number $\lambda$ (@def:eig-product). All arrows with this $\lambda$ are carried into each other, so they are the whole row. For the odd part it can fail. In a plane the only odd matrix is a quarter turn, times a number. Can you exchange a quarter turn with all moves? With turns you can. With a mirror you cannot, because the order of a turn and a mirror counts. So for ammonia the gap is closed: the three mirrors close it.

For the group $\mathrm{C_3}$ it is not closed. It has turns only, and its pair $x$, $y$ has the characters 2, −1, −1. The squared length is $4 + 1 + 1 = 6$, twice the number of moves. This is no contradiction. With complex numbers this pair can be cut into two rows of one direction each, and then all rules hold again. You can look at it in @exr:chr-c3-needs-pairs. All fifteen tables of this volume are free of this trouble, because each of their rows has the squared length $h$. The proof with complex numbers, for all finite groups, is in Math 3.0 (math3:A3).
