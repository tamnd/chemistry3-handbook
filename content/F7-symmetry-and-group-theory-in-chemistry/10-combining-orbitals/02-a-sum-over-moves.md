---
title: A sum over all moves
---

The three hydrogen atoms of ammonia bring three round clouds, and you know from Chapter 7 that the set is $\mathrm{A_1} + \mathrm{E}$. So one combination stays the same under all six moves, and two of them form a pair. But how do they look? The formula of Chapter 7 counts. It does not draw.

## One cloud becomes many {#sec:cmb-one-becomes-many}

Take one cloud, the 1s orbital $s_1$ of the first hydrogen atom, and do all six moves with it. The identity leaves it at its place. One turn carries it to the second atom, the other one to the third. One mirror goes through the first atom and leaves it, and the two others carry it to the third and to the second.

::: figure fig:cmb-one-becomes-many {fig=f7-10-one-becomes-many width=1}
One cloud under the six moves of ammonia, seen from above. It comes twice to each atom.
:::

Now add the six pictures. You get $2s_1 + 2s_2 + 2s_3$. No move changes this sum: it only exchanges the six members, and the sum does not care about their order. You have met this trick as the mean over all moves (@der:chr-mean-is-fixed). It makes something that behaves as the row of ones does.

What about the other rows? You want a sum that changes its sign under the mirrors, or that behaves as a pair. The idea is as simple as it can be: *do not count all moves with a plus. Count each move with its character.*

::: figure fig:cmb-multiply-and-add {fig=f7-10-multiply-and-add width=1}
The sum over the moves, line by line. Below each move stands the atom where the cloud arrives. The three lines under it are the rows of the table, and at the right is the sum.
:::

::: example ex:cmb-ammonia-three (Three combinations for ammonia)
*First write where $s_1$ goes.* $E$: $s_1$. $C_3$: $s_2$. $C_3^2$: $s_3$. The three mirrors: $s_1$, $s_3$, $s_2$.

*Row $\mathrm{A_1}$*, with 1, 1, 1: $s_1 + s_2 + s_3 + s_1 + s_3 + s_2 = 2\,(s_1 + s_2 + s_3)$.

*Row $\mathrm{A_2}$*, with 1, 1, −1: $s_1 + s_2 + s_3 - s_1 - s_3 - s_2 = 0$.

*Row $\mathrm{E}$*, with 2, −1, 0: $2s_1 - s_2 - s_3$.

The sum for $\mathrm{A_2}$ is nothing, and this is right: the set is $\mathrm{A_1} + \mathrm{E}$ and has no $\mathrm{A_2}$ in it. The row $\mathrm{E}$ gives one combination, and it must have two.

*The partner.* Start from the second atom: $2s_2 - s_1 - s_3$. From the third one: $2s_3 - s_1 - s_2$. These are three functions, but not three independent ones, because their sum is zero. Take the difference of the last two, $3s_2 - 3s_3$. A factor does not matter, so the partner is $s_2 - s_3$.

*Lengths.* The squares of 2, −1, −1 add up to 6, and those of 0, 1, −1 to 2. If you neglect the small overlap between the hydrogen atoms, the three finished combinations are
$$ \frac{s_1 + s_2 + s_3}{\sqrt3}, \qquad \frac{2s_1 - s_2 - s_3}{\sqrt6}, \qquad \frac{s_2 - s_3}{\sqrt2} . $$
:::

::: figure fig:cmb-three-from-three {fig=f7-10-three-from-three width=1 interactive=three-from-three}
The three combinations of the hydrogen atoms of ammonia. The size of a ball is its share, and its colour is the sign. The first belongs to $\mathrm{a_1}$, and the two others are the pair $\mathrm{e}$.
:::

::: figure fig:cmb-another-atom {fig=f7-10-start-from-another-atom width=1}
The same sum for $\mathrm{E}$, started from each of the three atoms. The three pictures add up to nothing, so only two of them are independent.
:::

::: figure fig:cmb-wrong-row {fig=f7-10-wrong-row-gives-zero width=0.85}
The sum for the row $\mathrm{A_2}$. Each atom is reached twice, once with plus and once with minus.
:::

## The tool and its name {#sec:cmb-projection}

::: derivation der:cmb-projection (The sum over the moves) {lean="none: proved on the page for rows of signs, and on the optional page for all rows; it uses the right angles of the table"}
For the row $i$ with the characters $\chi_i(R)$ and the first number $l_i$ take
$$ \hat P_i = \frac{l_i}{h} \sum_R \chi_i(R)\, R . $$ {#eq:cmb-projection}

This is a **projection operator**. It gets a function, and it gives back the part of this function that belongs to the row $i$.

**What comes out is in the row.** Look first at a row of signs, where $l_i = 1$. Let the move $Q$ act on the result:
$$ Q\,\hat P_i f = \frac1h \sum_R \chi_i(R)\, QR\,f . $$
While $R$ runs over all moves, $S = QR$ runs over all moves too, each once (@prop:mtb-each-once). The signs multiply as the moves do, so $\chi_i(S) = \chi_i(Q)\chi_i(R)$, and $\chi_i(R) = \chi_i(Q)\chi_i(S)$ because a sign times itself is 1. So
$$ Q\,\hat P_i f = \chi_i(Q)\,\frac1h \sum_S \chi_i(S)\, S\,f = \chi_i(Q)\,\hat P_i f . $$
The move $Q$ multiplies the result by $\chi_i(Q)$. This is what it means to be in the row $i$.

**What was in the row stays.** If $f$ is in this row already, then $Rf = \chi_i(R) f$, and the sum has $h$ equal members $\chi_i(R)^2 f = f$. So $\hat P_i f = f$. The factor $l_i/h$ is there for this.

**What was in another row is wiped out.** If $f$ is in another row $j$ of signs, the sum is $\frac1h\sum_R \chi_i(R)\chi_j(R)\, f$, and this is zero, because the rows stand at right angles.
:::

*What is proved here?* The first two steps are proved for each row of signs. The third leans on the right angles, and you check these in each table. For the rows $\mathrm{E}$ and $\mathrm{T}$ the same three sentences hold. The reason stands in @sec:cmb-optional, and you can leave it out.

::: definition def:cmb-adapted-combination (Combination of a row) {lean="none: a name"}
A combination of equal orbitals on equal atoms that belongs to one row of the table is a **symmetry-adapted combination**. It does what this row says under each move of the molecule.
:::

There is a test that needs no extra work. The parts of all rows together must give back the function that you started with. For $s_1$ with the factors:
$$ \tfrac13(1, 1, 1) + \tfrac13(2, -1, -1) = (1, 0, 0) . $$
Nothing is lost, and nothing is counted twice.

::: figure fig:cmb-does-it-behave {fig=f7-10-does-it-behave width=1}
The test with a move. The combination of $\mathrm{a_1}$ is the same after a turn. One member of the pair becomes a mixture of both members, and the mixture stays inside the pair.
:::

What does a turn do with one member of the pair? It carries (2, −1, −1) to (−1, 2, −1). This is neither the old pattern nor its opposite. But write $a$ for (2, −1, −1) and $b$ for (0, 1, −1), and you find $(-1, 2, -1) = -\tfrac12 a + \tfrac32 b$. A turned member is a mixture of the two members and of nothing else. That is the reason why you cannot separate a pair: a move leads from one member to the other, and a move cannot change the energy.

::: remark
In the exercises the factor $l_i/h$ is often left out, because only the pattern counts. You need the factor for the test above, and when you do the sum twice.
:::

## Why it works for the pairs, too (optional) {#sec:cmb-optional}

::: derivation der:cmb-projection-pairs (The sum over the moves for $\mathrm{E}$ and $\mathrm{T}$) {lean="none: the proof stands on the page; it uses the right angles of the table and the theorem on symmetric matrices"}
Let the functions of one row $j$ be arrows in a space of $l_j$ directions. Each move is a matrix $\mathsf D_j(R)$ there, and $\hat P_i$ is the matrix $\mathsf P = \frac{l_i}{h}\sum_R \chi_i(R)\,\mathsf D_j(R)$.

**It does not matter if a move comes before or after.** Walk round with $Q$: $Q\,\mathsf P\,Q^{-1}$ has the members $\chi_i(R)\,QRQ^{-1}$. The move $QRQ^{-1}$ is in the same class as $R$ and has the same character (@def:mtb-class). So the sum has only changed its order, and $Q\,\mathsf P = \mathsf P\,Q$.

**It is a symmetric matrix.** The matrices of the moves keep lengths, so turning the rows into columns gives the matrix of the way back. A move and its way back have the same character here. So the sum contains with each matrix also its mirror picture across the diagonal.

**It is a multiple of 1.** A symmetric matrix has an arrow $\mathbf v$ that it only stretches, $\mathsf P\mathbf v = p\,\mathbf v$ (@thm:eig-spectral). Take all arrows that are stretched by this $p$. Each move carries them into each other, since $\mathsf P\,Q\mathbf v = Q\,\mathsf P\mathbf v = p\,Q\mathbf v$. But the row $j$ cannot be cut. So these are all arrows, and $\mathsf P$ multiplies everything by $p$.

**Which number is $p$?** The sum of the diagonal of $\mathsf P$ is $l_j\,p$. It is also $\frac{l_i}{h}\sum_R \chi_i(R)\chi_j(R)$, and this is $l_i$ for $i = j$ and zero for two different rows. So $p = 1$ in the row $i$ and $p = 0$ in all others.
:::

::: figure fig:cmb-check-triangle {fig=f7-10-check-which-combination width=1}
For the check: four patterns on the hydrogen atoms of ammonia.
:::

::: check chk:cmb-triangle
1. Which of the patterns in @fig:cmb-check-triangle belong to a row, and to which one? One of them is a mixture of two rows. Which parts has it?
2. Start from $s_3$ and compute the sum for the row $\mathrm{E}$.
3. The sum for a row gives nothing. Which two reasons can there be? *Hint: start from (0, 1, −1) and use the row $\mathrm{A_1}$.*
4. Apply $\hat P$ of $\mathrm{A_1}$, with its factor, to (1, 1, 1). What comes out, and which step of @der:cmb-projection did you test?
:::
