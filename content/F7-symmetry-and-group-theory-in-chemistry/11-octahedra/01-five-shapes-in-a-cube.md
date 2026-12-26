---
title: Five shapes in a cube
---

Think of a cube of cardboard in your hand. Hold it between two fingers at the middles of two opposite faces. A quarter turn brings it back. Now hold it at two opposite corners. A quarter turn does not fit any more, but a third of a turn does. At the middles of two opposite edges only the half turn fits.

## One cube, three kinds of axes {#sec:oct-cube}

A cube has three axes through its faces, four through its corners and six through its edges. An octahedron has the same axes, because its corners stand at the middles of the faces of a cube. So the three axes through the faces are $x$, $y$ and $z$, and the six ligands sit on them.

::: figure fig:oct-cube-axes {fig=f7-11-cube-with-its-axes width=1 interactive=cube-with-its-axes}
The cube, and the octahedron inside it. Three axes go through faces, four through corners and six through edges.
:::

A clover leaf fits an axis through the faces well: a quarter turn about it brings the leaf back, with plus and minus exchanged. It does not fit an axis through the corners at all. A turn by 120° carries the leaf into another plane. This is the reason why no clover leaf can stay by itself in an octahedron.

## Who goes into whom {#sec:oct-who}

The names of the d orbitals are short formulas. The name $xy$ says: this cloud is plus where $x$ and $y$ have equal signs, and minus where they have different ones. The name $x^2 - y^2$ says plus near the $x$ axis and minus near the $y$ axis. The full name of $z^2$ is $2z^2 - x^2 - y^2$: plus near the $z$ axis, and minus in the ring round it.

::: figure fig:oct-five-signs {fig=f7-11-five-signs-of-d width=1}
The five d clouds with their signs, and the axes. Three have their lobes between the axes, and two have them on the axes.
:::

This is all that you need, because a move is easy to do with a formula. Each move of the cube carries axes into axes. It exchanges the letters $x$, $y$ and $z$, and it puts a minus before some of them. Nothing else can happen.

*The products.* Take a quarter turn about the $x$ axis. It carries the $y$ axis to $z$, and $xy$ becomes $xz$. A product of two different letters stays a product of two different letters, under each of the 48 moves. There are three such products: $xy$, $xz$ and $yz$. They go into each other, up to a sign, and they never leave their circle.

::: figure fig:oct-turn-xy {fig=f7-11-turn-xy-into-xz width=1 interactive=turn-xy-into-xz}
A quarter turn about the $x$ axis carries the clover leaf $xy$ into the clover leaf $xz$.
:::

*The squares.* In $x^2 - y^2$ and $2z^2 - x^2 - y^2$ a minus before a letter does nothing. Only the exchange of the letters counts. Turn by 120° about the corner (1, 1, 1): $x$ goes to $y$, $y$ to $z$, and $z$ to $x$. Then $x^2 - y^2$ becomes $y^2 - z^2$.

But there is no d orbital $y^2 - z^2$ in the list of five. Is something missing? No. It is a mixture of the two that are there:
$$ y^2 - z^2 = -\tfrac12\,(x^2 - y^2) - \tfrac12\,(2z^2 - x^2 - y^2) . $$ {#eq:oct-third-leaf}
Do the sum on paper: $x^2$ drops out, $y^2$ comes once, and $z^2$ comes with −1. You know this from ammonia. A turned member of a pair is a mixture of the two members and of nothing else (@fig:cmb-does-it-behave).

::: figure fig:oct-three-fold {fig=f7-11-three-fold-turn-of-d width=1 interactive=three-fold-turn-of-d}
The turn by 120° about a corner of the cube. Three clover leaves go round in a ring. In the pair each member becomes a mixture of both.
:::

So the shape with the ring is less strange than it looks. There are three clover leaves with their lobes on the axes: $x^2 - y^2$, $y^2 - z^2$ and $z^2 - x^2$. Add all three, and you get zero. So only two of them are independent. The custom takes $x^2 - y^2$ as the first one. For the second one it takes the sum of two leaves:
$$ (z^2 - x^2) + (z^2 - y^2) = 2z^2 - x^2 - y^2 . $$
I2 tells this story with pictures and charges (@sec:cfs-z-squared).

::: figure fig:oct-why-z-squared {fig=f7-11-why-z-squared-is-two width=1}
Two leaves make the shape with the ring. On the $z$ axis both are plus. On $x$ and on $y$ only one of them has a lobe, and the two minus lobes join to a ring.
:::

## Write it as a list of characters {#sec:oct-characters}

::: derivation der:oct-five-into-two-and-three (Five are two and three) {lean="none: five sums of a diagonal, done on the page"}
**Each move is a matrix with five rows.** Its diagonal says how much of each function stays at its place. The sum of the diagonal is the character (@prop:mtx-stay-or-go).

**One turn from each kind.**

| | $xy$ | $xz$ | $yz$ | $x^2-y^2$ | $z^2$ | sum |
| ---------------------- | ---- | ---- | ---- | ---- | ---- | ---- |
| $E$ | 1 | 1 | 1 | 1 | 1 | 5 |
| $C_3$: $x \to y \to z \to x$ | 0 | 0 | 0 | −½ | −½ | −1 |
| $C_2'$: $x \leftrightarrow y$, $z \to -z$ | 1 | 0 | 0 | −1 | 1 | 1 |
| $C_4$: $x \to y$, $y \to -x$ | −1 | 0 | 0 | −1 | 1 | −1 |
| $C_2$: $x \to -x$, $y \to -y$ | 1 | −1 | −1 | 1 | 1 | 1 |

For $C_3$ the first −½ stands in @eq:oct-third-leaf. The second one you find in the same way: $2x^2 - y^2 - z^2$ has $-\tfrac12$ of $2z^2 - x^2 - y^2$ in it.

**Cut the table in two.** No move carries one of the first three into one of the last two. So the two parts have lists of their own. The first three add up to 3, 0, 1, −1, −1, and this is the row $\mathrm{T_2}$. The last two add up to 2, −1, 0, 0, 2, and this is the row $\mathrm{E}$.

**The centre.** The inversion reverses $x$, $y$ and $z$ together. A product of two letters does not notice it. All five are even and get a small g.
$$ \text{five d orbitals} = \mathrm{e_g} + \mathrm{t_{2g}} $$
:::

::: figure fig:oct-five-characters {fig=f7-11-five-characters width=1}
The five numbers on the diagonal for one turn from each kind, and their sums.
:::

::: example ex:oct-count-of-d (The same from the list)
Suppose that you have only the list 5, −1, 1, −1, 1 and the table of the 24 turns (@fig:apt-octahedron). Count each row with @prop:apt-reduction. Do not forget how many turns are in each kind: 1, 8, 6, 6, 3.

- $\mathrm{A_1}$: $(5 - 8 + 6 - 6 + 3)/24 = 0$.
- $\mathrm{A_2}$, with 1, 1, −1, −1, 1: $(5 - 8 - 6 + 6 + 3)/24 = 0$.
- $\mathrm{E}$, with 2, −1, 0, 0, 2: $(10 + 8 + 0 + 0 + 6)/24 = 1$.
- $\mathrm{T_1}$, with 3, 0, −1, 1, −1: $(15 + 0 - 6 - 6 - 3)/24 = 0$.
- $\mathrm{T_2}$, with 3, 0, 1, −1, −1: $(15 + 0 + 6 + 6 - 3)/24 = 1$.

One pair and one set of three. *The check:* $2 + 3 = 5$. And 0 for $\mathrm{A_1}$ says that no d orbital, and no mixture of them, stays as it is under all moves of the octahedron.
:::

What have you learned about energies? Put *anything* round the atom that has the symmetry of an octahedron: six ligands, eight, or a whole crystal. The levels of the five d orbitals can be two at most, one for three orbitals and one for two. This is certain, and no force was needed for it. *Which of the two levels is higher, and by how much, you do not know yet.*

::: pitfall
Large letters name rows and states, small letters name orbitals (@prop:cmb-names-in-small-letters). The letter $\mathrm{e}$ here is the name of a row with two members. It has nothing to do with the charge or the sign of the electron.
:::

::: figure fig:oct-check-kind {fig=f7-11-check-which-kind width=0.85}
For the check: a round cloud, a p cloud and a d cloud at the middle of an octahedron.
:::

::: check chk:oct-shapes
1. To which rows of the octahedron do the three clouds in @fig:oct-check-kind belong? Give each one its small g or u.
2. What does a quarter turn about the $z$ axis make from $yz$? And what does a half turn about the same axis make from it?
3. A friend says: "The turn by 120° carries $z^2$ into $x^2$, and $x^2$ is no d orbital. So the turn is not allowed." What is the answer?
4. An atom sits in a surrounding with the symmetry of an octahedron, and somebody measures three different energies for its d electrons. What do you suspect?
:::
