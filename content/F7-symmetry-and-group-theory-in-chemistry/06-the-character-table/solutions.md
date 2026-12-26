---
title: Solutions
---

## Check yourself

::: answer chk:chr-ways
1. −1. Each plus field lands on a minus field, and each minus field on a plus field.
2. 1. The fields move on by two, and the signs come out as before. It is the row 1, 1, −1, the row of the wheel.
3. The other way. A mirror that holds the axis reverses the turn, wherever the axis points.
4. The zero is a sum of 1 and −1. The mirror leaves one arrow of the pair as it is and reverses the other one. Nothing is destroyed.
:::

::: answer chk:chr-mean
1. (1, 1, 1) has the mean (1, 1, 1). (3, 0, 0) has it too. (1, 1, 0) has the mean (2/3, 2/3, 2/3). The two others, (2, −1, −1) and (0, 1, −1), have the mean zero, because their numbers add up to zero.
2. No. The sum is −2. It must be zero for each row except the row of ones.
3. (0, 0, 5). The part along the axis stays, and the parts across cancel.
4. Some move would stand twice in the new sum, and another one would be missing. The sum would have other members, and line 4 would fail.
:::

::: answer chk:chr-by-hand
1. −1. The first row with the second: $1 + 2 + 3 \cdot ? = 0$. The second row with itself then gives $1 + 2 + 3 = 6$.
2. The sums with $\mathrm{A_1}$ and with $\mathrm{A_2}$: both give 4 in place of 0. The squared length is still 6, so this test by itself would not have found it.
3. 1, 1, 1, 1, 2. Five squares that add up to 8.
4. Only (a). The sentence (b) is stated and checked for the tables of this volume. The sentence (c) is checked, and it speaks of ammonia only.
:::

::: answer chk:chr-water
1. (a) $\mathrm{B_2}$. (b) $\mathrm{A_1}$. (c) $\mathrm{B_1}$. (d) $\mathrm{A_2}$.
2. In u rows. The inversion turns each arrow round, so each gives −1. $z$ is in $\mathrm{A_u}$, $x$ and $y$ are in $\mathrm{B_u}$.
3. Two rows: $\mathrm A$ with 1, 1 and $\mathrm B$ with 1, −1.
4. $C_2\,\sigma(xz) = \sigma(yz)$. The signs give $1 \cdot 1 = 1$, and not −1.
:::

::: answer chk:chr-printed
1. $\mathrm{B_g}$: one direction, reversed by a step about the main axis, even at the centre. $\mathrm{A_2''}$: one direction, left as it is by the main turn, reversed by a half turn across it, and reversed by the mirror $\sigma_\mathrm{h}$. $\mathrm{T_{2g}}$: three directions, the second row of this kind, even. $\mathrm{E_u}$: two directions, odd.
2. No. The letters g and u need a centre, and primes are used when there is none.
3. The moves mix the two turns with each other. They are one pair and may not be taken apart.
4. The molecule bends in two directions at a right angle, and the frequency is the same. The program has put a straight molecule into the brick, which gives two names. In the right table it is one row with two directions.
:::

## First steps

::: answer exr:chr-c2h-boxes
Both numbers are 1.
:::

::: solution exr:chr-c2h-boxes
(a) $C_2\,\sigma_\mathrm{h} = i$. For $\mathrm{B_g}$ this is $(-1)(-1) = 1$. For $\mathrm{A_u}$ use $i\,\sigma_\mathrm{h} = C_2$: $(-1)(-1) = 1$.

(b) $\mathrm{B_g}$ with $\mathrm{A_g}$: $1 - 1 + ? - 1 = 0$, so the number is 1. $\mathrm{A_u}$ with $\mathrm{A_g}$: $1 + ? - 1 - 1 = 0$, so it is 1 again.

(c) Yes. The letter g says 1 for the centre. The letter $\mathrm A$ says 1 for a step about the main axis.
:::

::: answer exr:chr-g-and-u
(a) trans-1,2-Dichloroethene, benzene, xenon tetrafluoride and carbon dioxide. (b) In u rows, always. (c) In g rows, always. (d) $\mathrm{A_g}$ and $\mathrm{B_u}$.
:::

::: solution exr:chr-g-and-u
(a) The letters need a centre of symmetry. Water, methane and ammonia have none.

(b) The inversion carries $(x, y, z)$ to $(-x, -y, -z)$ in each molecule that has it. So each arrow gives −1.

(c) A turn does what the arrow does, times the sign of the volume (@pit:chr-wheel). For the inversion this is $(-1)(-1) = 1$. You can also see it: walk round the axis, and let a second person stand at the opposite side of the circle all the time. The second person goes round the same way.

(d) The half turn and the inversion exchange the two chlorine atoms, and the mirror $\sigma_\mathrm{h}$ leaves both in place. The pattern (1, 1) gives 1, 1, 1, 1: $\mathrm{A_g}$. The pattern (1, −1) gives 1, −1, −1, 1: $\mathrm{B_u}$.
:::

::: answer exr:chr-card-of-four
(a) A: 1, 1, 1, 1. B: 1, −1, −1, 1. C: 1, −1, 1, −1. D: 1, 1, −1, −1. (b) $E$ gives 1, the others give neither 1 nor −1. The mean has 1/4 in each field. (d) B and D have changed, each by −1.
:::

::: solution exr:chr-card-of-four
(a) The order is $E$, $C_2$, $m_1$, $m_2$. B has plus at the left. The half turn and the upright mirror line exchange left and right, and $m_2$ does not. C has plus at the top. The half turn and $m_2$ exchange top and bottom. D has plus at the upper left and at the lower right. The half turn exchanges these two, so D stays. Each mirror carries a plus to a minus. With $m_1$ in the place of $\sigma(xz)$ and $m_2$ in the place of $\sigma(yz)$ these are the rows $\mathrm{A_1}$, $\mathrm{B_2}$, $\mathrm{B_1}$ and $\mathrm{A_2}$.

(b) Each move other than $E$ carries the plus to another field. The four pictures fill the four fields once. A quarter of the sum has 1/4 everywhere.

(c) At the upper left all four patterns have a plus, and the sum is 4. At the upper right it is $1 - 1 + 1 - 1 = 0$, at the lower left $1 + 1 - 1 - 1 = 0$, and at the lower right $1 - 1 - 1 + 1 = 0$. A quarter of this is F. So a pattern that belongs to no row is a sum of patterns that do.

(d) Whoever stands behind the glass has left and right exchanged. This is the move $m_1$. C looks the same. B and D come out with opposite signs, as the column $m_1$ says. In your drawing B has its plus fields at the right, and D has them at the upper right and at the lower left.
:::

::: answer exr:chr-say-before
(a) Against the clock. (b) With the clock, as your finger. (c) Up stays up. The arrow at the mirror is reversed: the image points at you. (d) The arrow has 1 and −1. The wheel has −1 and 1.
:::

::: solution exr:chr-say-before
(a) The mirror exchanges near and far. Left and right stay. If the finger goes from the left through the far side to the right, its image goes from the left through the near side to the right. So the sense is reversed. (@fig:chr-wheel shows the same with a clock.)

(b) The axis of these circles points at the mirror. Left and right stay, and up and down stay. The image goes along with the finger. For you both go with the clock.

(c) The mirror hangs upright and holds the direction "up". It reverses the direction that points at it.

(d)

| | Mirror holds the axis | Mirror across the axis |
| ---- | -------- | -------- |
| arrow | 1 | −1 |
| wheel | −1 | 1 |

The two lines are opposite in each place. This is the sign of the volume.

(e) From above you see a line for the mirror and a circle on each side of it, with opposite senses. From the side you see the mirror as an upright line. The two circles are flat strokes at the same height, and in this view you cannot tell the sense. One view is not enough here.
:::

## With more thought

::: answer exr:chr-c2-and-ci
(a) $M$ done twice is $E$, so the number is 1 or −1. (b) Three times the rows 1, 1 and 1, −1. (c) No. (d) $\mathrm{C_2}$: $z$ in $\mathrm A$, $x$ and $y$ in $\mathrm B$. $\mathrm{C_i}$: all three in $\mathrm{A_u}$. $\mathrm{C_s}$: $x$ and $y$ in $\mathrm{A'}$, $z$ in $\mathrm{A''}$.
:::

::: solution exr:chr-c2-and-ci
(a) A half turn, an inversion and a mirror done twice change nothing. So $n^2 = 1$, and $n = 1$ or $n = -1$.

(b) The table of moves is the same for all three groups: $MM = E$. So the numbers are the same. The names are $\mathrm A$ and $\mathrm B$ for $\mathrm{C_2}$, $\mathrm{A_g}$ and $\mathrm{A_u}$ for $\mathrm{C_i}$, and $\mathrm{A'}$ and $\mathrm{A''}$ for $\mathrm{C_s}$.

(c) $M$ carries $\mathbf{v} + \mathsf{D}(M)\mathbf{v}$ to itself, because the two parts change places. It carries $\mathbf{v} - \mathsf{D}(M)\mathbf{v}$ to its opposite. Half of the sum of both is $\mathbf{v}$. So each arrow is made of one that stays and one that is reversed. Each of these two is a piece with one direction. A set with two or more directions therefore always falls apart.

(d) A half turn about $z$ leaves $z$ and reverses $x$ and $y$. The inversion reverses all three. The mirror in the plane of $x$ and $y$ reverses only $z$.
:::

::: answer exr:chr-d2h-right-angles
(b) $\mathrm{B_{3g}}$. (d) All seven sums with other rows find it. The squared length does not.
:::

::: solution exr:chr-d2h-right-angles
(a) $\mathrm{B_{1u}}$ is 1, 1, −1, −1, −1, −1, 1, 1, and $\mathrm{B_{2u}}$ is 1, −1, 1, −1, −1, 1, −1, 1. The products are 1, −1, −1, 1, 1, −1, −1, 1. Four are plus and four are minus, and the sum is 0.

(b) The products are the row 1, −1, −1, 1, 1, −1, −1, 1. This is $\mathrm{B_{3g}}$. Two u rows give a g row, because $(-1)(-1) = 1$ for the centre.

(c) In a g row the second half repeats the first half. In a u row it is the first half times −1. So the products of the second half are those of the first half times −1, and both halves cancel.

(d) The wrong number is larger by 2. In the sum with another row this changes the result by 2 or by −2, because each other row has 1 or −1 in this column. So all seven sums are wrong. The square of 1 and of −1 is the same, so the squared length stays 8.
:::

::: answer exr:chr-first-numbers
(a) 1, 1, 1, 1, 2. (b) 1, 1, 1, 1, 2, 2. (c) 1, 1, 2, 3, 3, for instance methane.
:::

::: solution exr:chr-first-numbers
(a) Let $a$ be the number of twos and $b$ the number of ones. A three has the square 9 and is too large. $a + b = 5$ and $4a + b = 8$ give $3a = 3$, so there is one two.

(b) A three would leave 3 for five other squares, which is too little. $a + b = 6$ and $4a + b = 12$ give $a = 2$.

(c) A four has the square 16 and leaves 8 for four squares. With $c$ twos and $4 - c$ ones, $4c + 4 - c = 8$ asks for $3c = 4$, which is no whole number. So there is no four. With two threes, 6 is left for three squares: 4, 1 and 1. With one three, 15 is left for four squares: $3c = 11$, no. With no three, $3c = 19$, no. Only 1, 1, 2, 3, 3 is left. Methane has 24 moves in 5 classes. The group of the 24 turns of an octahedron has it too.

(d) Four squares must add up to 6. $a + b = 4$ and $4a + b = 6$ give $3a = 2$. There is no solution. A group with six moves has three classes or six.
:::

::: answer exr:chr-mean-test
(a) K: 3. L: 2. M: 5/6. N: 3. (b) M. (d) $(12 + 0 + 2)/6 = 7/3$.
:::

::: solution exr:chr-mean-test
(a) K: $(12 + 2 \cdot 0 + 3 \cdot 2)/6 = 18/6 = 3$. L: $(5 + 2 \cdot 2 + 3 \cdot 1)/6 = 12/6 = 2$. M: $(3 + 2 \cdot 1 + 0)/6 = 5/6$. N: $(9 - 1 + 1 + 3)/4 = 3$.

(b) M. The mean counts patterns that no move changes, so it is a whole number.

(c) It counts the patterns that all moves leave as they are. For K: all four atoms step along the axis together. Or all three hydrogen atoms step away from the axis by the same length. Or the nitrogen atom steps up and nothing else moves. These are three patterns, and all others that stay are sums of them.

(d) 14/6 is 7/3. The fraction would have warned you.
:::

::: answer exr:chr-thirty-six
(a) Both have the squared length 3. (b) 2, −1, −1, 0, 0, 0, with the squared length $3 + 3 = 6$. (d) They have the same number for all moves of a class.
:::

::: solution exr:chr-thirty-six
(a) In the order $E$, $C_3$, $C_3^2$, $\sigma_1$, $\sigma_2$, $\sigma_3$, "12" is 0, $-\tfrac{\sqrt3}{2}$, $\tfrac{\sqrt3}{2}$, 0, $-\tfrac{\sqrt3}{2}$, $\tfrac{\sqrt3}{2}$, and "21" is 0, $\tfrac{\sqrt3}{2}$, $-\tfrac{\sqrt3}{2}$, 0, $-\tfrac{\sqrt3}{2}$, $\tfrac{\sqrt3}{2}$. The products are 0, −3/4, −3/4, 0, 3/4, 3/4, with the sum 0. Each squared length is $4 \cdot \tfrac34 = 3$.

(b) You get 2, −1, −1, 0, 0, 0. This is the row $\mathrm E$, written for each move. The two lists stand at a right angle, so their squared lengths add up, as in a triangle with a right angle: $3 + 3 = 6$.

(c) The list is 0, 0, 0, 2, −1, −1. With the ones: $2 - 1 - 1 = 0$. With the signs: the same with a minus, 0. With the row $\mathrm E$ each product has a factor zero.

(d) The rows of the table have one number for each class. A list that is built from them has three free numbers, so three arrows are enough. The list in (c) has 2, −1, −1 on three mirrors of one class. It can tell the mirrors apart, and no row of a table can do this.
:::

::: answer exr:chr-other-book
(a) $\Gamma_5$ must have −2 for $C_2$. (b) $\mathrm{A_1}$, $\mathrm{A_2}$, $\mathrm{B_1}$, $\mathrm{B_2}$, $\mathrm E$. (c) $z$ in $\Gamma_1$, $x$ and $y$ in $\Gamma_5$. (d) $\mathrm{B_1}$ and $\mathrm{B_2}$ change places.
:::

::: solution exr:chr-other-book
(a) $\Gamma_1$ with $\Gamma_5$ gives $2 + 0 + 2 + 0 + 0 = 4$ in place of 0. The other three rows of signs give 4 with $\Gamma_5$ too, and all pairs without $\Gamma_5$ give 0. So the error is in $\Gamma_5$. With −2 all four sums are zero. The squared length is 8 in both cases and does not help. The meaning helps as well: a half turn reverses both arrows of the pair, and this gives −2.

(b) $\Gamma_1$ is the row of ones, $\mathrm{A_1}$. $\Gamma_2$ has 1 for a step about the main axis and −1 for $\sigma_\mathrm{v}$: $\mathrm{A_2}$. $\Gamma_3$ and $\Gamma_4$ have −1 for this step, so they are $\mathrm B$. $\sigma_\mathrm{v}$ gives 1 for $\Gamma_3$, which is $\mathrm{B_1}$, and −1 for $\Gamma_4$, which is $\mathrm{B_2}$. $\Gamma_5$ has two directions and is $\mathrm E$.

(c) The axis arrow $z$ stays in all moves. A quarter turn carries $x$ to $y$, so these are a pair: 2 for $E$, 0 for the quarter turn, −2 for the half turn, and 0 for each mirror.

(d) $\mathrm{A_1}$, $\mathrm{A_2}$ and $\mathrm E$ have equal numbers in the last two columns. Only $\mathrm{B_1}$ and $\mathrm{B_2}$ ask which mirror is which.
:::

::: answer exr:chr-oh-sums
(a) 55 sums with 550 products. (b) 6 sums with 18 products, less than a minute, against about 25 minutes. (c) 75 products.
:::

::: solution exr:chr-oh-sums
(a) Ten rows make $10 \cdot 9/2 = 45$ pairs and 10 squared lengths. Each of the 55 sums has ten products, one for each class.

(b) Ammonia has 3 pairs and 3 lengths, with three products each: 18. At two to three seconds this is about 45 s. The octahedron needs 1100 s to 1650 s, which is 18 to 28 minutes, and the adding comes on top.

(c) A g row and a u row always stand at a right angle (@exr:chr-d2h-right-angles). Two g rows give twice the sum of the small table, and so do two u rows. So the small table is enough: 10 pairs and 5 lengths with five products, 75 in all. This takes three or four minutes.

(d) It finds a single wrong number, and most pairs of wrong numbers. It cannot tell you if a column has the right heading: exchange the headings of two classes of the same size, and all sums stay as they were. And it says nothing about other groups.
:::

::: answer exr:chr-xef4-names
(a) Yes, $5 + 2 \cdot 2 = 9$. (b) 1 and −1. (c) In the new names $C_2'$ goes through fluorine atoms, in the old ones it went between them.
:::

::: solution exr:chr-xef4-names
(a) $15 - 6 = 9$. The list has five rows with one direction and two with two directions, which makes $5 + 4 = 9$.

(b) Let the four atoms in a ring have +, −, +, −. A half turn about a line through two opposite atoms leaves these two where they are and exchanges the two others, which have equal signs. The pattern stays: 1. A half turn about a line between the atoms exchanges neighbours, and these have opposite signs: −1.

(c) Now this motion is called $\mathrm{B_{1g}}$, with 1 for $C_2'$. So $C_2'$ is the axis through the atoms. Before it was called $\mathrm{B_{2g}}$, with −1 for $C_2'$. Then $C_2'$ was the axis between them.

(d) $\mathrm{A_{1g}}$ has 1 for both kinds of half turn, $\mathrm{A_{2u}}$ has −1 for both, and $\mathrm{E_u}$ has 0 for both. If you exchange the two kinds, nothing changes in these rows.
:::

## Harder

::: hint exr:chr-c3-needs-pairs
For (b), what is $C_3$ done three times? For (d), which complex numbers have the third power 1? Draw them as three points on a circle.
:::

::: answer exr:chr-c3-needs-pairs
(a) Three classes, so 1, 1, 1. (b) $n^3 = 1$, and only $n = 1$ is real. (c) 2, −1, −1, with the squared length 6. (d) 1, $\omega$, $\omega^2$ and 1, $\omega^2$, $\omega$, with $\omega = -\tfrac12 + \tfrac{\sqrt3}{2}\,\mathrm i$.
:::

::: solution exr:chr-c3-needs-pairs
(a) Where the order never counts, $QRQ^{-1} = R$, and each move is a class of its own. Three squares that add up to three are 1, 1 and 1.

(b) $C_3$ done three times is $E$, so $n^3 = 1$. $n^3 - 1 = (n - 1)(n^2 + n + 1)$, and the second factor is $(n + \tfrac12)^2 + \tfrac34$. For real $n$ it is never zero.

(c) A cut would need a line that a turn by 120° carries to itself. There is none in the plane. The characters are 2, −1, −1. The squared length is $4 + 1 + 1 = 6$, twice the number of moves.

(d) The solutions of $n^2 + n + 1 = 0$ are $\omega = -\tfrac12 + \tfrac{\sqrt3}{2}\,\mathrm i$ and its conjugate, which is $\omega^2$. The rows are 1, $\omega$, $\omega^2$ and 1, $\omega^2$, $\omega$. Their sum is 2, $\omega + \omega^2 = -1$ and again −1. This is the pair. With the conjugate, the first with itself is $1 + \omega\omega^* + \omega^2(\omega^2)^* = 3$, and the first with the second is $1 + \omega\,(\omega^2)^* + \omega^2\,\omega^* = 1 + \omega^2 + \omega = 0$. Many books print the two rows with a bracket and call them $\mathrm E$.
:::

::: hint exr:chr-order-never-counts
For (a) write down $QRQ^{-1}$. For (d) look at @exr:chr-c2-and-ci (c): cut with one move first. Then show that the other moves do not carry you from one piece to the other.
:::

::: answer exr:chr-order-never-counts
(b) There are as many rows as moves, and the first column has only ones. (c) From only ones it follows that there are as many classes as moves.
:::

::: solution exr:chr-order-never-counts
(a) $QRQ^{-1} = RQQ^{-1} = R$. So nothing else is in the class of $R$.

(b) There are $h$ classes, so $h$ rows. Their $h$ squares add up to $h$, and none is smaller than 1. So all are 1.

(c) If all squares are 1 and their sum is $h$, there are $h$ rows and therefore $h$ classes. Each class then has a single move. So $QRQ^{-1} = R$ for all $Q$, and this is $QR = RQ$.

(d) Take a move $M$. As in @exr:chr-c2-and-ci each arrow is the sum of one that $M$ leaves and one that $M$ reverses. So the space falls into two pieces, the "plus" piece and the "minus" piece of $M$. Let $N$ be another move, and let $\mathbf{v}$ be in the plus piece. Then $\mathsf{D}(M)\,\mathsf{D}(N)\mathbf{v} = \mathsf{D}(N)\,\mathsf{D}(M)\mathbf{v} = \mathsf{D}(N)\mathbf{v}$, so $\mathsf{D}(N)\mathbf{v}$ is in the plus piece too. The same holds for minus. So both pieces are blocks for all moves. Now cut each piece with $N$, and go on until all moves are used. In the end each move gives a whole piece the number 1 or −1. Then each single arrow in it is a piece of its own, with one direction.
:::

::: hint exr:chr-wheel-in-d3h
Ask for each move whether its axis or its mirror holds $z$, or stands across it. For the turns, multiply the number of the arrow by the sign of the volume.
:::

::: answer exr:chr-wheel-in-d3h
(b) $z$ is in $\mathrm{A_2''}$, and $R_z$ is in $\mathrm{A_2'}$. (c) $x$, $y$: 2, −1, 0, 2, −1, 0, the row $\mathrm{E'}$. $R_x$, $R_y$: 2, −1, 0, −2, 1, 0, the row $\mathrm{E''}$. (d) The mirror $\sigma_\mathrm{h}$.
:::

::: solution exr:chr-wheel-in-d3h
(a) The arrow $z$: $E$ and $C_3$ leave it, 1 and 1. The half turns across it reverse it, −1. $\sigma_\mathrm{h}$ and $S_3$ reverse it, −1 and −1. The mirrors $\sigma_\mathrm{v}$ hold it, 1. For the turn $R_z$ multiply by the sign of the volume, which is 1 for the first three classes and −1 for the last three: 1, 1, −1, 1, 1, −1.

(b) Both have one direction and 1 for $C_3$: the letter is $\mathrm A$. Both have −1 for the half turn across the axis: the small number is 2. $\sigma_\mathrm{h}$ reverses $z$: two primes. It leaves the wheel, which lies flat in it: one prime.

(c) The sums for $x$ and $y$ are 2, −1 and 0 for the first three classes. The mirror $\sigma_\mathrm{h}$ leaves both arrows, 2. $S_3$ does to them what $C_3$ does, −1. A mirror $\sigma_\mathrm{v}$ leaves one direction and reverses the other, 0. For the turns the last three numbers get a minus: −2, 1, 0.

(d) In ammonia there is no $\sigma_\mathrm{h}$. In boron trifluoride $\sigma_\mathrm{h}$ leaves the arrows $x$ and $y$, because they lie in it. It reverses the turns about them, because it holds their axes. One more move, and a row of the small table falls apart into two rows of the larger one.
:::
