---
title: Fewer moves
---

Two swings hang side by side, and two children of equal weight sit on them. Exchange the children, and nothing has changed. Now give one child a bag of sand. The two swings are no longer equal, and nobody has touched the other swing.

::: figure fig:brk-bag {fig=f7-12-bag-on-one-swing width=1}
Two equal swings, and the same two after one of them got a bag. What was a pair is now two single things.
:::

## What is left {#sec:brk-lost}

The octahedron has 48 moves. Pull the two ligands on the $z$ axis out a little, both by the same amount. Which moves are left? Every move that leaves the $z$ axis on its place is still good. Every move that carries it to $x$ or $y$ is lost.

::: figure fig:brk-gets-long {fig=f7-12-octahedron-gets-long width=1 interactive=octahedron-gets-long}
An octahedron that is pulled along $z$. The quarter turn about $z$ stays. The quarter turn about $x$ would carry a far ligand to a near place, so it is lost.
:::

Count them. The $z$ axis can go to 3 places in the full octahedron, and each place takes an equal share of the 48 moves (@prop:knd-count). So 16 moves are left. They are the moves of the flat square, and the box is $\mathrm{D_{4h}}$. It is a subgroup of $\mathrm{O_h}$ (@def:mtb-subgroup).

::: definition def:brk-descent (Going down) {lean="none: a definition, with nothing to prove"}
A thing with the box $G$ loses some of its moves, and the subgroup $H$ of $G$ is left. The way from the rows of $G$ to the rows of $H$ is called **descent in symmetry**.
:::

What becomes of a row, for instance of the pair $\mathrm{E_g}$? The two functions $z^2$ and $x^2-y^2$ are still there. The moves that are left do with them what they did before. So the characters of these moves have not changed. Only the others are gone.

::: figure fig:brk-cross-out {fig=f7-12-cross-out-the-moves width=1}
The rows $\mathrm{E_g}$ and $\mathrm{T_{2g}}$ of the octahedron, for the turns. Strike out the moves that are lost. Sort the ones that stay into the classes of the square.
:::

::: proposition prop:brk-cross-out-and-take-apart (Cross out and take apart) {lean="none: the character of a move depends on the move and on the functions, and neither has changed"}
A set of functions has the characters $\chi(R)$ in the box $G$. In a subgroup $H$ it has the same characters for the moves of $H$. To get its rows in $H$, cross out the lost moves and take the rest apart with the table of $H$.
:::

One step needs care. A class of $G$ can fall into pieces. The three half turns $3C_2$ of the octahedron go about $x$, $y$ and $z$. In the long octahedron the one about $z$ stands by itself, and the two about $x$ and $y$ are a class of their own. No quarter turn carries $x$ to $z$ any more. Both classes keep the old character.

::: example ex:brk-e-in-a-square (The pair becomes two single rows)
*Which moves are left?* Take the turns only, because $\mathrm{E_g}$ is even and stays even. Eight turns are left of 24: $E$, two quarter turns $C_4$ about $z$, the half turn $C_2$ about $z$, the half turns $2C_2'$ about $x$ and $y$, and the half turns $2C_2''$ about the two lines between them.

*Copy the characters.* In the octahedron $\mathrm{E}$ has 2 for $E$, 0 for a quarter turn, 2 for a half turn about an axis through the ligands, and 0 for a half turn about a line between them:
$$ 2,\ 0,\ 2,\ 2,\ 0 . $$

*Take apart.* The rows of the square are in @fig:apt-square-table. For $\mathrm{A_1}$: $(2 + 0 + 2 + 4 + 0)/8 = 1$. For $\mathrm{B_1}$, with 1, −1, 1, 1, −1: $(2 + 0 + 2 + 4 + 0)/8 = 1$. For $\mathrm{A_2}$, with 1, 1, 1, −1, −1: $(2 + 0 + 2 - 4 + 0)/8 = 0$. Two rows of one are found, and the pair has two members, so you are done:
$$ \mathrm{E_g} \to \mathrm{A_{1g}} + \mathrm{B_{1g}} . $$

*Who is who?* The moves of the square leave $z^2$ as it is. This is $\mathrm{A_{1g}}$. A quarter turn reverses $x^2-y^2$, and this is $\mathrm{B_{1g}}$.
:::

::: example ex:brk-t2-in-a-square (Three become one and two)
The row $\mathrm{T_2}$ has 3, −1, −1, −1, 1 for the same five classes.

$\mathrm{B_2}$, with 1, −1, 1, −1, 1: $(3 + 2 - 1 + 2 + 2)/8 = 1$. The pair $\mathrm{E}$, with 2, 0, −2, 0, 0: $(6 + 0 + 2 + 0 + 0)/8 = 1$. Again the numbers of members fit, $1 + 2 = 3$:
$$ \mathrm{T_{2g}} \to \mathrm{B_{2g}} + \mathrm{E_g} . $$

The single one is $xy$, and the pair is $xz$ with $yz$. *Check it without a table:* the quarter turn about $z$ is still there and carries $xz$ into $yz$. So these two must stay together. No move that is left leads from them to $xy$.
:::

::: pitfall
The name $\mathrm{E_g}$ stands in both examples, and it means two different things. In the first example it is $z^2$ with $x^2-y^2$ in the box $\mathrm{O_h}$. In the second one it is $xz$ with $yz$ in the box $\mathrm{D_{4h}}$. Write the box beside the name whenever two boxes are on your paper.
:::

## The table of going down {#sec:brk-table}

You can do this once for each row and for each smaller box, and write the results into a table. Books print such tables at the end. You have made two entries in the column of the square by hand. The figure makes a third one, and the program of this volume made all of them.

::: figure fig:brk-by-hand {fig=f7-12-table-j-column-by-hand width=1}
The row $\mathrm{T_{1u}}$ on its way to the square, with all steps: copy, multiply, add, divide.
:::

| $\mathrm{O_h}$ | $\mathrm{T_d}$ | $\mathrm{D_{4h}}$ | $\mathrm{C_{4v}}$ | $\mathrm{D_3}$ |
| --- | --- | --- | --- | --- |
| $\mathrm{A_{1g}}$ | $\mathrm{A_1}$ | $\mathrm{A_{1g}}$ | $\mathrm{A_1}$ | $\mathrm{A_1}$ |
| $\mathrm{A_{2g}}$ | $\mathrm{A_2}$ | $\mathrm{B_{1g}}$ | $\mathrm{B_1}$ | $\mathrm{A_2}$ |
| $\mathrm{E_g}$ | $\mathrm{E}$ | $\mathrm{A_{1g}} + \mathrm{B_{1g}}$ | $\mathrm{A_1} + \mathrm{B_1}$ | $\mathrm{E}$ |
| $\mathrm{T_{1g}}$ | $\mathrm{T_1}$ | $\mathrm{A_{2g}} + \mathrm{E_g}$ | $\mathrm{A_2} + \mathrm{E}$ | $\mathrm{A_2} + \mathrm{E}$ |
| $\mathrm{T_{2g}}$ | $\mathrm{T_2}$ | $\mathrm{B_{2g}} + \mathrm{E_g}$ | $\mathrm{B_2} + \mathrm{E}$ | $\mathrm{A_1} + \mathrm{E}$ |
| $\mathrm{A_{1u}}$ | $\mathrm{A_2}$ | $\mathrm{A_{1u}}$ | $\mathrm{A_2}$ | $\mathrm{A_1}$ |
| $\mathrm{A_{2u}}$ | $\mathrm{A_1}$ | $\mathrm{B_{1u}}$ | $\mathrm{B_2}$ | $\mathrm{A_2}$ |
| $\mathrm{E_u}$ | $\mathrm{E}$ | $\mathrm{A_{1u}} + \mathrm{B_{1u}}$ | $\mathrm{A_2} + \mathrm{B_2}$ | $\mathrm{E}$ |
| $\mathrm{T_{1u}}$ | $\mathrm{T_2}$ | $\mathrm{A_{2u}} + \mathrm{E_u}$ | $\mathrm{A_1} + \mathrm{E}$ | $\mathrm{A_2} + \mathrm{E}$ |
| $\mathrm{T_{2u}}$ | $\mathrm{T_1}$ | $\mathrm{B_{2u}} + \mathrm{E_u}$ | $\mathrm{B_1} + \mathrm{E}$ | $\mathrm{A_1} + \mathrm{E}$ |

In $\mathrm{D_{4h}}$ and $\mathrm{C_{4v}}$ the axes $C_2'$ and the mirrors $\sigma_\mathrm{v}$ go through the ligands. $\mathrm{C_{4v}}$ is what is left when one ligand of six is another one, and $\mathrm{D_3}$ is the box of three blades round a metal.

Read the table slowly, and four things come out.

- *A row of one stays a row of one.* It cannot fall apart. It can only get a new name.
- *The first row stays the first row.* A thing that all moves leave as it is does not notice when some of them are gone.
- *A loss of moves does not break each row.* In $\mathrm{D_3}$ the pair $\mathrm{E_g}$ is still a pair, because a turn by 120° is still there and mixes its members.
- *Two different rows can become the same.* In the tetrahedron the arrows $x$, $y$, $z$ and the clouds $xy$, $xz$, $yz$ are both $\mathrm{T_2}$. Things that were strangers may mix from now on.

::: proposition prop:brk-first-row-can-appear (The first row can appear) {lean="none: a statement on the table, with an example"}
A row that is not the first one in $G$ can become the first one in $H$, or have it as a part. A row that has the first row of $H$ in it can do things that were forbidden before.
:::

You know an example. In the octahedron $z^2$ and s have different rows and do not combine. In the long octahedron both are $\mathrm{A_{1g}}$, and nothing forbids it any more. Another one is $\mathrm{T_{1u}}$, the row of the three arrows. In $\mathrm{C_{4v}}$ it has $\mathrm{A_1}$ in it, and this part is the arrow $z$. An arrow in the first row means that the molecule can have a dipole. An octahedron with one other ligand can have one, and an octahedron with six equal ones cannot.

::: pitfall
The names $\mathrm{B_1}$ and $\mathrm{B_2}$ depend on a choice. Let the axes $C_2'$ go between the ligands and not through them, and all 1 and 2 of these two rows change places. Before you compare your column with a printed one, look which axes the book means.
:::

## Which box is in which {#sec:brk-family}

::: figure fig:brk-family {fig=f7-12-family-tree-of-groups width=1}
Some boxes inside the octahedron, with their numbers of moves. A line means that the lower one is a subgroup of the upper one. Beside each line stands a way to get there.
:::

Follow any line in the figure down. The lower number divides the upper one. This is no accident (@der:mtb-lagrange). And the quotient has a meaning that you can hold in your hand.

::: proposition prop:brk-number-of-ways (How many ways there are) {lean="none: it is the rule of the orbit from Chapter 2, used on whole shapes"}
A shape with $h$ moves changes into one with $h'$ moves, and it loses moves without getting new ones. Then the same change can happen in $h/h'$ ways. They are equally good, and the lost moves carry them into each other.
:::

The reason is @prop:knd-count, used on whole shapes in place of atoms. A move of the full octahedron carries an octahedron that is long along $z$ into one that is long along $x$, $y$ or $z$. How many moves leave it as it is? Its own 16. So there are $48/16 = 3$ ways.

::: figure fig:brk-many-ways {fig=f7-12-many-ways-down width=1 interactive=many-ways-down}
The same octahedron with one, two or three other ligands. The numbers of moves that are left are 8, 16, 4, 6 and 4.
:::

Exchange one ligand: 8 moves are left, and $48/8 = 6$. There are six places for it. For three blades round a metal, $48/6 = 8$: the threefold axis can be any of 4, and the propeller can have either hand. Count the ways before you look for them, and you will know when you have found all.

::: figure fig:brk-check-left {fig=f7-12-check-which-group-is-left width=0.85 interactive=check-which-group-is-left}
For the check: one ligand of six is another one.
:::

::: check chk:brk-moves
1. Which moves are left in @fig:brk-check-left? Name the box, and say which kinds of mirrors it has.
2. In this box, is the arrow $z$ in the first row? What does your answer say about a dipole?
3. The row $\mathrm{A_{2g}}$ of the octahedron has 1, 1, −1, −1, 1 for $E$, $C_3$, $C_2'$, $C_4$, $C_2$. Copy its characters for the five kinds of turns of the square, and find its row there.
4. A friend says: "Fewer moves, so there must be more levels." Give a case in the table where this is wrong.
:::
