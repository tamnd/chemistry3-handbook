---
title: Solutions
---

## Check yourself

::: answer chk:mtx-columns
1. A is a quarter turn about $z$ with the clock: $x$ goes to $-y$, and $y$ goes to $x$. In other words it is $C_4^3$. B is the inversion. C is the mirror that holds $z$ and the line at 45° between $x$ and $y$: these two arrows are exchanged. D is $S_3$: a turn by 120°, and $z$ is turned round.
2. The arrow $y$ goes to $-y$, and $z$ goes to $-z$. So the diagonal is 1, −1, −1, and all other numbers are zero.
3. A mirror, because the two numbers on the diagonal are opposite. The arrow $x$ goes to (0.6, 0.8), which is at 53°. The line stands at one half of this, at about 27°.
4. The arrow $y$ goes to (1, 1). It was one step long, and now it is 1.41 steps long. A molecule would have to stretch for this. It is no move.
:::

::: answer chk:mtx-multiply
1. The second one. In $\sigma_xC_4$ the turn is done first. It carries $x$ to $y$, and then the mirror that turns $y$ round makes $-y$. So the first column is (0, −1), but the figure has (0, 1). Somebody has multiplied in the other order.
2. $C_3^2$. The rows are $(-\tfrac12, \tfrac{\sqrt3}{2})$ and $(-\tfrac{\sqrt3}{2}, -\tfrac12)$, a turn by 240°.
3. Yes. $1 \times 1 = 1$ holds in each box. It is the smallest set there is, and it will have the first line in each table of Chapter 6.
4. Each box with two mirrors. $2 \times 2$ is 4, but two mirrors make a turn or $E$, and these have the number 1.
:::

::: answer chk:mtx-other-things
1. The columns are (1, 0, 0, 0), (0, 0, 1, 0), (0, 1, 0, 0) and (0, 0, 0, 1). It has 12 zeros. The sum of the diagonal is 2: two atoms stay.
2. One atom would arrive at two places at once. No move can do this.
3. The three small squares on the diagonal, because all atoms stay. In each one stands the matrix of $\sigma(yz)$: −1, 1, 1 on the diagonal.
4. Five atoms with three arrows make 15 rows and 225 numbers.
:::

::: answer chk:mtx-trace
1. $C_3$: only boron stays, and $1 \times 0 = 0$. $C_2$: boron and one fluorine atom stay, and $2 \times (-1) = -2$. $\sigma_\mathrm{h}$: all four stay, and $4 \times 1 = 4$. $\sigma_\mathrm{v}$: boron and one fluorine atom stay, and $2 \times 1 = 2$.
2. 2, −1 and 0. The arrow $z$ stays in all moves of ammonia and gives 1. Take it away from 3, 0 and 1.
3. The sum is 0 and the sign is plus. It is a turn with $2\cos\theta + 1 = 0$, so $C_3$ or its way back, about some axis at a slant.
4. No. All moves of one class have the same sum. So the two mirrors are in two classes.
:::

::: answer chk:mtx-blocks
1. A has three blocks of one number. B has one block of three. C has two: one of one number and one of two. D has two blocks of two: the rows 1 and 3 belong together, and so do 2 and 4. Put the rows and the columns in the order 1, 3, 2, 4, and you see them.
2. No. In B the directions are the three atoms, and in these directions there is no block. In the directions of the three patterns there are two. Whether a set *can* be cut is a question for all directions.
3. (1, 1) and (1, −1). The half turn exchanges the two atoms. The first pattern stays, and the second turns round and gets the number −1.
4. 6. The sum of a set is the sum of its blocks.
:::

## First steps

::: answer exr:mtx-ask-the-arrows
(a) The rows are (0, −1, 0), (1, 0, 0), (0, 0, 1). (b) The rows are (1, 0, 0), (0, 0, −1), (0, 1, 0). (c) As $C_3$, with −1 at the lower right. (d) (−2, 1, 3) and (1, −3, 2). The number along the axis stays.
:::

::: solution exr:mtx-ask-the-arrows
(a) $x$ goes to $y$: the column is (0, 1, 0). $y$ goes to $-x$: the column is (−1, 0, 0). $z$ stays.

(b) $x$ stays. $y$ goes to $z$: the column is (0, 0, 1). $z$ goes to $-y$: the column is (0, −1, 0).

(c) $S_3$ is a turn by 120° and then the mirror across $z$. The arrows $x$ and $y$ lie in the mirror, so for them only the turn counts. The arrow $z$ is turned round.
$$ \mathsf{D}(S_3) = \begin{pmatrix} -\tfrac12 & -\tfrac{\sqrt3}{2} & 0 \\ \tfrac{\sqrt3}{2} & -\tfrac12 & 0 \\ 0 & 0 & -1 \end{pmatrix} $$

(d) For (a) row on column gives $-2$, $1$, $3$, and for (b) it gives $1$, $-3$, $2$. A turn about $z$ does not change the height above the plane of $x$ and $y$, so the third number stays. In (b) it is the first one.
:::

::: answer exr:mtx-ten-sums
(a) 1.618, −0.618, 2.414, −0.382, 0.414, 0.732. (b) $C_3$; a mirror; $S_4$; $C_8$. (c) It would be a turn by 41.4°.
:::

::: solution exr:mtx-ten-sums
(a) With @prop:mtx-trace-of-moves: $2\cos 72° + 1 = 1.618$; $2\cos 144° + 1 = -0.618$; $2\cos 45° + 1 = 2.414$; $2\cos 72° - 1 = -0.382$; $2\cos 45° - 1 = 0.414$; $2\cos 30° - 1 = 0.732$.

(b) Plus means a turn, with $\cos\theta = (\chi - 1)/2$. Minus means an improper turn, with $\cos\theta = (\chi + 1)/2$. Sum 0 and plus: $\cos\theta = -\tfrac12$, so 120°. Sum 1 and minus: $\cos\theta = 1$, so 0° and a mirror. Sum −1 and minus: $\cos\theta = 0$, so 90°, which is $S_4$. Sum 2.414 and plus: 45°.

(c) $\cos\theta = 0.75$, so $\theta = 41.4°$. This lies between $C_9$ with 40° and $C_8$ with 45°. If you repeat it, 41.4° does not close a round after 8 or 9 steps. The numbers of the program are not exact, or the thing is no move of the molecule.
:::

::: answer exr:mtx-ethene-stays
(b) $E$ 6; $C_2(z)$ 2; $C_2(y)$ 0; $C_2(x)$ 0; $i$ 0; $\sigma(xy)$ 0; $\sigma(xz)$ 2; $\sigma(yz)$ 6. (c) In the same order: 18, −2, 0, 0, 0, 0, 2, 6.
:::

::: solution exr:mtx-ethene-stays
(a) From the tip of $x$ you see the flat molecule in full, with $z$ upright and $y$ to the right: a carbon atom above and one below, and two hydrogen atoms on each. From the tip of $z$ you look along the double bond. The upper carbon atom hides the lower one, and the two upper hydrogen atoms hide the two lower ones. You see a straight line H, C, H.

(b) The axis $z$ goes through both carbon atoms and no hydrogen atom, so $C_2(z)$ holds two. The axes $x$ and $y$ go through the middle of the double bond, where no atom is. There is no atom at the middle for $i$. The mirror $\sigma(xy)$ stands across the bond and holds nothing. The mirror $\sigma(xz)$ holds the bond with the two carbon atoms. The mirror $\sigma(yz)$ is the plane of the molecule.

(c) Three for each atom under $E$, −1 for each under a half turn, and 1 for each under a mirror: $6 \times 3$, $2 \times (-1)$, 0, 0, 0, 0, $2 \times 1$ and $6 \times 1$.
:::

::: answer exr:mtx-three-fingers
(a) Thumb at your face, forefinger to the left, middle finger down. (b) Thumb up, forefinger at your face, middle finger to the right. (e) A turn by 120° about the line that goes equally far to the right, up and toward you.
:::

::: solution exr:mtx-three-fingers
(a) After $R$ the thumb points up, the forefinger to the left, and the middle finger still at your face. Then $Q$ carries "up" to "toward your face", leaves "left", and carries "toward your face" to "down".

(b) After $Q$ the thumb still points to the right, the forefinger at your face and the middle finger down. Then $R$ carries "right" to "up", leaves "toward your face", and carries "down" to "right".

(c) Write where thumb, forefinger and middle finger point:
$$ \mathsf{D}(QR) = \begin{pmatrix} 0 & -1 & 0 \\ 0 & 0 & -1 \\ 1 & 0 & 0 \end{pmatrix}, \qquad \mathsf{D}(RQ) = \begin{pmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix} . $$

(d) You see the thumb as a point, because it comes at you. The forefinger points to the left and the middle finger down. Your friend on the right looks at your hand from the side and sees your face on the *left* of it. So for the friend the thumb points to the left and the middle finger down. The forefinger points away from the friend, and you draw an empty ring for it.

(e) The sum of the diagonal is 0, and no mirror was used. So it is a turn by 120°. The arrows are carried in a ring, $x$ to $y$ to $z$ to $x$. The line that is equally far from all three, through (1, 1, 1), stays. The first product is a turn by 120° too, about the line through (1, −1, 1).
:::

## With more thought

::: answer exr:mtx-two-mirrors
(b) A turn by $2(\beta - \alpha)$, from the first mirror toward the second. (c) It goes the other way round. (d) $C_3$.
:::

::: solution exr:mtx-two-mirrors
(a) The mirror at $\alpha$ stands on the right:
$$ \begin{pmatrix} \cos 2\beta & \sin 2\beta \\ \sin 2\beta & -\cos 2\beta \end{pmatrix}\begin{pmatrix} \cos 2\alpha & \sin 2\alpha \\ \sin 2\alpha & -\cos 2\alpha \end{pmatrix} . $$
The number at the upper left is $\cos 2\beta\cos 2\alpha + \sin 2\beta\sin 2\alpha = \cos(2\beta - 2\alpha)$. The number at the lower left is $\sin 2\beta\cos 2\alpha - \cos 2\beta\sin 2\alpha = \sin(2\beta - 2\alpha)$. The second column gives $-\sin(2\beta - 2\alpha)$ and $\cos(2\beta - 2\alpha)$.

(b) This is @eq:mtx-turn with $\theta = 2(\beta - \alpha)$. It is @prop:kal-two-mirrors once more, now with nothing but cosines.

(c) $\alpha$ and $\beta$ change places, and the angle gets a minus.

(d) First $\sigma_2$ at 120°, then $\sigma_1$ at 0°. The angle is $2(0° - 120°) = -240°$, and this is the same as 120°. So $\sigma_1\sigma_2 = C_3$, as the table of Chapter 4 says.
:::

::: answer exr:mtx-methane-atoms
(a) $C_3$: 1 stays, 2 to 3, 3 to 4, 4 to 2. $C_2$: 1 and 4 change, 2 and 3 change. $S_4$: 1 to 3, 3 to 4, 4 to 2, 2 to 1. $\sigma_\mathrm{d}$: 1 and 4 stay, 2 and 3 change. (c) $E$ 4, $C_3$ 1, $C_2$ 0, $S_4$ 0, $\sigma_\mathrm{d}$ 2. (d) 3, 0, −1, −1, 1: always one less.
:::

::: solution exr:mtx-methane-atoms
(a) Put the numbers of each corner into the rule. For $C_3$ the corner 2, which is (1, −1, −1), goes to (−1, 1, −1), and this is the corner 3. The others go in the same way.

(b) Each column has its 1 where the atom arrives.
$$ C_3\!: \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \end{pmatrix} \quad C_2\!: \begin{pmatrix} 0 & 0 & 0 & 1 \\ 0 & 0 & 1 & 0 \\ 0 & 1 & 0 & 0 \\ 1 & 0 & 0 & 0 \end{pmatrix} \quad S_4\!: \begin{pmatrix} 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 1 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 \end{pmatrix} \quad \sigma_\mathrm{d}\!: \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix} $$

(c) and (d) The sums count the atoms that stay. For the arrows use the table under @prop:mtx-trace-of-moves. In each class the atoms have one more than the arrows. This one is the pattern (1, 1, 1, 1), which no move changes. So the set of the four atoms looks like the number 1 and the set of $x$, $y$, $z$ put together, as for ammonia. The sums do not prove it yet, because we do not know yet whether equal sums mean equal sets. Chapters 6 and 7 come back to this.
:::

::: answer exr:mtx-sf6-arrows
(a) 21. (b) In the order of the problem: 21, 0, −1, 3, −3, −3, 0, 3, −1, 5. (c) The total is 48, and the result is 1.
:::

::: solution exr:mtx-sf6-arrows
(b) Count the atoms that stay, and multiply.

| Class | Atoms that stay | Sum for three arrows | Sum for 21 arrows |
| ------ | --- | --- | --- |
| $E$ | 7 | 3 | 21 |
| $8C_3$ | 1 | 0 | 0 |
| $6C_2'$ | 1 | −1 | −1 |
| $6C_4$ | 3 | 1 | 3 |
| $3C_2$ | 3 | −1 | −3 |
| $i$ | 1 | −3 | −3 |
| $8S_6$ | 1 | 0 | 0 |
| $6\sigma_\mathrm{d}$ | 3 | 1 | 3 |
| $6S_4$ | 1 | −1 | −1 |
| $3\sigma_\mathrm{h}$ | 5 | 1 | 5 |

A mirror $\sigma_\mathrm{h}$ holds two of the axes and so four fluorine atoms and sulfur. A mirror $\sigma_\mathrm{d}$ holds one axis with two fluorine atoms, and sulfur. For $S_4$ the two fluorine atoms on the axis change places.

(c) $21 + 0 - 6 + 18 - 9 - 3 + 0 + 18 - 6 + 15 = 48$, and $48/48 = 1$. The number tells how many patterns of the 21 arrows no move changes. There is one: all six fluorine atoms go outward by the same length.
:::

::: answer exr:mtx-benzene-numbers
(a) 1296 and 31,104. (b) About 8.6 hours without a pause. (c) 2592. (d) Twelve.
:::

::: solution exr:mtx-benzene-numbers
(a) Twelve atoms with three arrows give 36 rows. $36^2 = 1296$, and $24 \times 1296$ is 31,104.

(b) $31104/3600 = 8.64$. This is a long working day for one molecule.

(c) Each atom goes to one place, so each matrix has twelve filled small squares of nine numbers. $24 \times 12 \times 9 = 2592$, which is one twelfth of all.

(d) One sum for each of the twelve classes. $31104/12 = 2592$, so for each number that you need there are 2592 in the whole set. And you find each of the twelve by looking at the model.
:::

::: answer exr:mtx-phone
(a) 0.9903, 0.1392, −0.1392, 0.9903. (b) To (2189, 1207): 189 points out on the right, and 293 points below the old upper edge. (c) An arrow becomes shorter by 0.015 percent, and the corner misses by about 2 points. (d) 72 percent of the points are left.
:::

::: solution exr:mtx-phone
(a) You need a turn by −8°. $\cos 8° = 0.9903$ and $\sin 8° = 0.1392$. In @eq:mtx-turn the minus goes to the lower left.

(b) $0.9903 \times 2000 + 0.1392 \times 1500 = 2189$ and $-0.1392 \times 2000 + 0.9903 \times 1500 = 1207$. The old corner was at 2000 and 1500.

(c) With 0.99 and 0.14 the length of the first column is $\sqrt{0.99^2 + 0.14^2} = 0.99985$. The corner goes to (2190, 1205), which is 2.2 points away from the right place. You would hardly see this once. But if a program turns a picture many times by a small angle and rounds each time, the mistakes add up.

(d) After the turn four thin corners of the old frame are empty, and the phone must cut them away. The rest is made as large as the screen, so all things look larger. For the size, turn the thought round. The new frame, smaller by a factor $s$, must lie inside the turned photograph. Its corner reaches $s(2000\sin 8° + 1500\cos 8°)$ toward the long edge, and this may be 1500 at most. So $s = 0.850$. The other pair of edges allows 0.914, so it does not matter. The part of the points that is left is $s^2 = 0.72$.
:::

::: answer exr:mtx-pixels
(a) To (0, 0) and (3, 3). The point (2, 2) stays. (b) The rows are (0, 1) and (−1, 0), and then you add 0 and 4. Rows are counted downward. (c) $(4 - c,\ 4 - r)$. (d) $(r,\ N - 1 - c)$, and back with $(N - 1 - r,\ c)$.
:::

::: solution exr:mtx-pixels
(a) The point (4, 0) is at the upper right. It goes to the upper left, which is right for a quarter turn against the clock. A point stays if $c = r$ and $r = 4 - c$, so $c = r = 2$, the middle.

(b) The new $c$ is $0 \cdot c + 1 \cdot r + 0$, and the new $r$ is $-1 \cdot c + 0 \cdot r + 4$. For axes with $y$ upward these rows would be a turn with the clock. But the arrow for the rows points *down*. If you look at the sheet from behind, or if you mirror one axis, each turn changes its direction. The two added numbers are needed because the origin of the program lies in the corner and not in the middle.

(c) $(c, r)$ goes to $(r, 4 - c)$ and then to $(4 - c, 4 - r)$. Each number is counted from the other side.

(d) For $N$ points the last column has the number $N - 1$. For the way back solve the rule: if $c' = r$ and $r' = N - 1 - c$, then $c = N - 1 - r'$ and $r = c'$.
:::

::: answer exr:mtx-whole-numbers
(b) −1 in both. (c) The rows are (1, −1) and (1, 0), and the square is $C_3$. (d) Only turns by 180°, 120°, 90° and 60°, and $E$.
:::

::: solution exr:mtx-whole-numbers
(a) The arrows $a$, $b$ and $-a-b$ are equally long and stand at 0°, 120° and 240°, like the three hydrogen atoms of ammonia. A turn by 120° carries $a$ to $b$: the column is (0, 1). It carries $b$ to $-a-b$: the column is (−1, −1). The rows are (0, −1) and (1, −1).

(b) $0 + (-1) = -1$. In @fig:mtx-ammonia-six it is $-\tfrac12 - \tfrac12 = -1$. By @eq:mtx-trace the sum does not change with the axes. In the proof nobody said that the new axes stand at a right angle.

(c) A turn by 60° carries $a$ to $a + b$, and $b$ to $-a$. So the columns are (1, 1) and (−1, 0). The product with itself has the rows (0, −1) and (1, −1). This is $C_3$.

(d) The sum of the diagonal is a whole number, and it is $2\cos\theta$. So $2\cos\theta$ is −2, −1, 0, 1 or 2, and $\theta$ is 180°, 120°, 90°, 60° or 0°. For $C_5$ it would be $2\cos 72° = 0.618$, which is not whole. This is why you find flat tiles with three, four or six sides that fill a floor by simple steps, and no regular tile with five sides. A single molecule has no such steps, and it may have a $C_5$.
:::

## Harder

::: hint exr:mtx-trace-product
Write the double sum and exchange the names of the two counting letters. For (c) take $\mathsf{B}\mathsf{C}$ as one matrix.
:::

::: answer exr:mtx-trace-product
(b) Both are the sum of $a_{ij}b_{ji}$ over all $i$ and $j$. (c) $\sigma_1\sigma_2C_3 = C_3^2$ has the sum −1, and $\sigma_2\sigma_1C_3 = E$ has the sum 2, for $x$ and $y$. (d) The two sums are equal.
:::

::: solution exr:mtx-trace-product
(a) Row $i$ on column $i$: $(\mathsf{A}\mathsf{B})_{ii} = \sum_j a_{ij}b_{ji}$. So $\operatorname{tr}(\mathsf{A}\mathsf{B}) = \sum_i\sum_j a_{ij}b_{ji}$.

(b) In the same way $\operatorname{tr}(\mathsf{B}\mathsf{A}) = \sum_i\sum_j b_{ij}a_{ji}$. The letters $i$ and $j$ only count. Call the first one $j$ and the second one $i$, and you have $\sum_j\sum_i a_{ij}b_{ji}$. These are the same $n^2$ products in another order.

(c) Take $\mathsf{B}\mathsf{C}$ as one matrix. By (b) it may change places with $\mathsf{A}$. So three factors may walk in a ring. For the second part take $\sigma_1$, $\sigma_2$ and $C_3$ of ammonia. From the table $\sigma_1\sigma_2 = C_3$, so $\sigma_1\sigma_2C_3 = C_3^2$ with the sum −1. But $\sigma_2\sigma_1 = C_3^2$, so $\sigma_2\sigma_1C_3 = E$ with the sum 2.

(d) If you exchange rows and columns, the diagonal stays where it is. So a move and its way back have the same sum, in each set of turns and mirrors, even if they are not in one class.
:::

::: hint exr:mtx-square-set
For (d) look for a line that each move carries to itself. Which moves destroy the lines at 0° and 90°? What is left must be a group, so its order divides 8.
:::

::: answer exr:mtx-square-set
(b) $C_4$ and $m_4$. (c) 2 for $E$, −2 for $C_2$, and 0 for the other six. (d) No. Take away the two quarter turns and two mirrors.
:::

::: solution exr:mtx-square-set
(a) By their rows. $E$: (1, 0), (0, 1). $C_4$: (0, −1), (1, 0). $C_2$: (−1, 0), (0, −1). $C_4^3$: (0, 1), (−1, 0). $m_1$: (1, 0), (0, −1). $m_2$: (0, 1), (1, 0). $m_3$: (−1, 0), (0, 1). $m_4$: (0, −1), (−1, 0).

(b)
$$ m_2m_1\!: \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} = C_4, \qquad m_1C_4\!: \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} = \begin{pmatrix} 0 & -1 \\ -1 & 0 \end{pmatrix} = m_4 $$

(c) The classes are $E$; the two quarter turns; $C_2$; $m_1$ and $m_3$; $m_2$ and $m_4$ (@exr:mtb-square-card). Three of them have the sum 0, so you cannot tell these three apart by this set.

(d) The mirror $m_1$ leaves only the lines at 0° and 90°, and a quarter turn exchanges these two. So no line stays for all eight moves. A smaller group has at most four moves, because its order divides 8. The four turns by themselves do not help, because a quarter turn moves each line. But $E$, $C_2$, $m_1$ and $m_3$ hold the lines at 0° and 90°. All four matrices have numbers only on the diagonal. This is the group of water. With $m_2$ and $m_4$ in place of $m_1$ and $m_3$ you get the same with the lines at 45° and 135°.
:::

::: hint exr:mtx-one-by-one
Use what a move gives with $E$, and with its way back. For (b), what do single numbers do that matrices do not: may you exchange them?
:::

::: answer exr:mtx-one-by-one
(b) Two: all moves 1, or 1 for the turns and −1 for the mirrors. (c) Four. (d) It is a set again, with the sums 2, −1, 0. It is nothing new.
:::

::: solution exr:mtx-one-by-one
(a) The definition asks for $n(E) = 1$. With the way back, $n(R)\,n(R^{-1}) = n(E) = 1$, so $n(R)$ is not zero. A mirror done twice is $E$, so $n(\sigma)^2 = 1$ and $n(\sigma) = \pm 1$.

(b) $\sigma_2 = C_3\sigma_1C_3^{-1}$ is the mirror $\sigma_1$ carried on by the turn, and $\sigma_3$ follows in the same way: the mirrors are in one class. Single numbers may be exchanged, so $n(QRQ^{-1}) = n(Q)\,n(R)\,n(Q)^{-1} = n(R)$, and all moves of a class have the same number. Each turn is a product of two mirrors, so its number is $(\pm 1)^2 = 1$. Only the sign of the mirrors is free, and both choices agree with the whole table. That makes two sets.

(c) In water $\sigma(xz)$ and $\sigma(yz)$ are in two classes, so each sign is free. $C_2$ is their product and gets the product of the signs. That makes $2 \times 2 = 4$ sets. A program that tried all signs for ammonia and for water found two and four as well.

(d) Let $s(R)$ be the sign. Then $s(Q)\mathsf{D}(Q)\,s(R)\mathsf{D}(R) = s(QR)\,\mathsf{D}(QR)$, because numbers may walk through a matrix. So the products still fit. The turns keep their sums 2 and −1, and a mirror has $-0 = 0$. The sums are the old ones. In fact it is the old set, written with axes that are turned by 90°. So a poor set of signs makes a set out of a set. Here it gave an old one, but in Chapter 6 this is a quick way to find a line of a table that is still missing.
:::
