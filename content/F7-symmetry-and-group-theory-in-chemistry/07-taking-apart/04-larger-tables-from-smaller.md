---
title: Larger tables from smaller ones
---

The table of the octahedron has a hundred numbers. You will write all of them down in this section and the next, and you will need two ideas: the four tools of @sec:chr-four-tools, and the trick with one more sign from @sec:chr-one-more-sign. It would be a waste to learn the numbers by heart.

## The same numbers for other moves {#sec:apt-same-numbers}

Take a windmill with three wings and the axis of a half turn along each wing. It has the moves $E$, two turns and three half turns, and its box is $\mathrm{D_3}$. Ammonia has $E$, two turns and three mirrors. Write the table of moves for both, and put half turns in place of mirrors: it is one and the same table. The characters follow from the table of moves. So $\mathrm{D_3}$ has the numbers of $\mathrm{C_{3v}}$, and nothing has to be computed.

::: figure fig:apt-same-table {fig=f7-07-same-table-other-moves width=1}
Three half turns about axes in the plane, or three mirrors through the main axis. The numbers of the table are the same for both. Only the names over the columns change.
:::

What does change is who lives where. A mirror of ammonia leaves the arrow $z$ as it is, and a half turn about an axis across reverses it. So $z$ is in $\mathrm{A_1}$ in ammonia and in $\mathrm{A_2}$ in the windmill. *The numbers belong to the pattern of the moves, and the side columns belong to the moves in space.*

## One more sign {#sec:apt-double}

Now put a flat molecule in place of the windmill, for instance boron trifluoride. It has the six moves of $\mathrm{D_3}$ and one more mirror, the plane $\sigma_\mathrm{h}$ in which it lies. This mirror does nothing but reverse $z$, and so it does not matter if you do it before a turn or after it. This is the case of @sec:chr-one-more-sign. Each of the three rows of $\mathrm{D_3}$ makes two rows of $\mathrm{D_{3h}}$. One prime means that $\sigma_\mathrm{h}$ gives +, two primes that it gives −.

::: figure fig:apt-double {fig=f7-07-double-by-a-mirror width=1}
The table of $\mathrm{D_{3h}}$ from the one of $\mathrm{D_3}$. The block at the upper left is copied three times, once with a minus.
:::

You have 12 moves, 6 classes and 6 rows, and $1 + 1 + 4 + 1 + 1 + 4 = 12$. The right angles need no new sums. Between two rows with one prime the sum is twice a sum of $\mathrm{D_3}$. Between a row with one prime and a row with two, the second half takes away what the first half gave.

Ethane in its usual shape has $\mathrm{D_3}$ too, and a centre $i$ in place of the plane. It makes the same six rows, with g and u: this is $\mathrm{D_{3d}}$. Two tables for the price of one.

## The square {#sec:apt-square}

A pyramid on a square, like $\ce{BrF5}$, has the box $\mathrm{C_{4v}}$ with eight moves: $E$, two quarter turns $C_4$, the half turn $C_2$, two mirrors $\sigma_\mathrm{v}$ through the corners and two mirrors $\sigma_\mathrm{d}$ between them. There are five classes. Five squares that add up to eight can only be $1 + 1 + 1 + 1 + 4$.

*The four rows of signs.* Two quarter turns make $C_2$, so $C_2$ gets +. A quarter turn and a mirror $\sigma_\mathrm{v}$ make a mirror $\sigma_\mathrm{d}$. So you may choose a sign for $C_4$ and a sign for $\sigma_\mathrm{v}$, and the sign for $\sigma_\mathrm{d}$ is their product. Two times two choices make four rows.

*The pair.* The arrows $x$ and $y$ give 2 for $E$ and 0 for a quarter turn, which carries each onto the line of the other. They give −2 for the half turn, and 0 for each mirror.

::: figure fig:apt-square-allene {fig=f7-07-square-and-allene width=1 interactive=square-and-allene}
Two things with eight moves in five classes: a pyramid on a square, and allene. Where the one has a quarter turn, the other has a quarter turn with a mirror across. One table of numbers does for both.
:::

*And allene.* It has no quarter turn. It has the improper turn $S_4$, two half turns $C_2'$ across the axis and two mirrors $\sigma_\mathrm{d}$ (@ex:knd-allene). Again two improper turns make $C_2$, and $S_4$ with a $C_2'$ makes a $\sigma_\mathrm{d}$. The table of the moves has the same pattern, so $\mathrm{D_{2d}}$ has the numbers of $\mathrm{C_{4v}}$. You will find the places of $x$, $y$ and $z$ in @exr:apt-d2d-from-c4v.

*The flat square*, like xenon tetrafluoride, has the turns of the pyramid, four half turns across and a centre. The turns make $\mathrm{D_4}$, again with the same numbers. The centre doubles it: $\mathrm{D_{4h}}$ has ten rows. Take care with the pair. Its numbers under the turns come from the arrows $x$ and $y$. The centre reverses both arrows, so $x$ and $y$ themselves are in $\mathrm{E_u}$ and not in $\mathrm{E_g}$.

::: figure fig:apt-square-table {fig=f7-07-table-of-the-square width=1}
The table of the flat square with the tool that gave each row. The right half and the lower half are copies, and only the block of the u rows has the opposite sign.
:::

Why are there two rows with the letter $\mathrm{B}$? Both change the sign in a quarter turn. They differ in where their lines of zero lie.

::: figure fig:apt-two-b {fig=f7-07-two-kinds-of-b width=1}
Two clouds on a square. The cloud $x^2 - y^2$ points at the four corners, and the cloud $xy$ points between them. A half turn about a line through two corners leaves the first as it is and reverses the second. Plus and minus are signs of a function and not charges.
:::

The cloud $x^2 - y^2$ is in $\mathrm{B_{1g}}$, and the cloud $xy$ is in $\mathrm{B_{2g}}$. For the four ligands of a square this difference is large: one cloud looks at them, the other one looks past them. Volume I2 makes a whole theory from it.

::: figure fig:apt-where-from {fig=f7-07-check-where-from width=0.85}
For the check: three rows of the pyramid on a square, without their names.
:::

::: check chk:apt-larger
1. Which tool gives each of the three rows of @fig:apt-where-from? What are their names?
2. Is the arrow $z$ in a row with one prime or with two primes in $\mathrm{D_{3h}}$? And $x$, $y$?
3. The box $\mathrm{D_{3d}}$ has twelve moves. Write the row $\mathrm{E_u}$ from the row $\mathrm{E}$ of $\mathrm{D_3}$. The order of the classes is $E$, $2C_3$, $3C_2$, $i$, $2S_6$, $3\sigma_\mathrm{d}$.
4. Can you double the table of ammonia with the inversion $i$ to get a table for ammonia itself?
:::
