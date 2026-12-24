---
title: Solutions
---

## Check yourself

::: answer chk:mtb-one-then-the-other
1. The mirror $\sigma_3$ holds place 3 and exchanges the places 1 and 2. You read b a c. The same mirror brings them back.
2. $\sigma_1C_3 = \sigma_2$, $C_3\sigma_2 = \sigma_1$ and $\sigma_2\sigma_3 = C_3$. Without the card: in each of these rows five boxes are full, and the sixth move is the one that is missing.
3. The mirror $\sigma_1$ belongs to place 1 of the table and not to a corner of the card. On place 1 lies c. So c stays, and a and b change places. You read c b a.
4. It is $\sigma_2$. The mirror is done first. The two turns after it are a full round.
:::

::: answer chk:mtb-group
1. Yes. The sum of two whole numbers is a whole number, 0 does nothing, the way back of 3 is −3, and brackets do not matter in a sum. The odd numbers are no group: 1 and 1 are 2, and 0 is missing.
2. $S_4$ twice is $C_2$, three times is $S_4^3$, and four times is $E$. So it has at least $E$, $C_2$ and $S_4^3$ besides.
3. $C_3\sigma_1 = \sigma_3$, and a mirror is its own way back: $\sigma_3$. Or with the rule: $\sigma_1C_3^2$, which is $\sigma_3$ in the table.
4. The two mirrors make a half turn $C_2$, which is missing. With it the list is closed: these are the four moves of water.
:::

::: answer chk:mtb-order
1. $E$ has 1, the two quarter turns have 4, the half turn has 2, and each of the four mirrors has 2.
2. $R^2$ has 3, $R^3$ has 2, and $R^4$ has 3.
3. None. $E$ changes places with each move.
4. Yes. From the start you come to $C_2(z)$, then to $C_2(y)$, then to $C_2(x)$, and then to $E$.
:::

::: answer chk:mtb-subgroup
1. No, because 5 does not divide 12. In the picture two rows of five are full, and two moves are left over. If the first row were closed, they would need a full row of their own.
2. Only $E$; $E$ with $C_2$; $E$ with the one mirror; $E$ with the other mirror; all four.
3. Only 1 and 7. A mirror has the order 2, and 2 does not divide 7. So it can have none.
4. Ten. The number can be divided by 5 and by 2.
:::

::: answer chk:mtb-class
1. A and B. In A the two turns are by 60° to one side and to the other, and a mirror carries the one to the other. In B both mirrors go through two carbon atoms. In C one mirror goes through atoms and the other between them. In D one half turn is about the axis across the ring, and the other about an axis in the plane of the ring.
2. Three. The turns change places with each other, so $QC_3Q^{-1} = C_3$ for each $Q$ of the group. In ammonia it is a mirror that brings $C_3$ to $C_3^2$, and the propeller has no mirror.
3. No. The size of a class divides 10, and 4 does not.
4. In $5 \times 8 = 40$ boxes.
:::

## First steps

::: answer exr:mtb-water-table
(a) $C_2$: $(-x, -y, z)$. $\sigma$: $(x, -y, z)$. $\sigma'$: $(-x, y, z)$. (b) $E$ on the whole diagonal, and two different moves out of $C_2$, $\sigma$, $\sigma'$ make the third. (c) $E$ goes with $E$. The other three can be paired in any way, so there are 6 ways.
:::

::: solution exr:mtb-water-table
(b) Follow the signs. $\sigma$ changes the sign of $y$, and then $\sigma'$ changes the sign of $x$. Together both signs are changed, and this is $C_2$. The other pairs go in the same way, and the order does not matter, because each move only changes signs.

| | $E$ | $C_2$ | $\sigma$ | $\sigma'$ |
| --- | --- | --- | --- | --- |
| $E$ | $E$ | $C_2$ | $\sigma$ | $\sigma'$ |
| $C_2$ | $C_2$ | $E$ | $\sigma'$ | $\sigma$ |
| $\sigma$ | $\sigma$ | $\sigma'$ | $E$ | $C_2$ |
| $\sigma'$ | $\sigma'$ | $\sigma$ | $C_2$ | $E$ |

(c) The table of the mattress has the same rule: each done twice is $E$, and two different ones make the third. The rule does not prefer one of the three. So each of the $3 \times 2 \times 1 = 6$ ways to pair them gives equal tables.
:::

::: answer exr:mtb-way-back-s4
(a) $C_2$, $S_4^3$, $E$. (b) Order 4, and the way back is $S_4^3$. (c) $C_4^3$ after $S_4$ leaves a mirror over.
:::

::: solution exr:mtb-way-back-s4
(a) Twice: the turns add up to 180°, and the two mirrors cancel. That is $C_2$. Three times: 270° and one mirror are left, which is $S_4^3$. Four times: 360° and four mirrors, which is $E$.

(b) $E$ comes at the fourth time. The move before it, $S_4^3$, is the way back.

(c) $C_4^3$ undoes the turn and not the mirror. After $S_4$ and $C_4^3$ the thing has been mirrored across the axis. The way back must undo both parts. Besides, methane has no $C_4^3$ at all.
:::

::: answer exr:mtb-one-sided-mattress
(a) $E$ and $C_2(z)$. (b) A table of four boxes with $E$, $C_2$, $C_2$, $E$. Yes, it is a subgroup. (c) Yes: turn it round flat, each time. (d) By a quarter it does not fit the bed.
:::

::: solution exr:mtb-one-sided-mattress
(a) $C_2(x)$ and $C_2(y)$ bring the hard side up, so they are not allowed.

(b) $C_2C_2 = E$, so the pair is closed.

(c) There are two positions, and a move of the order 2 goes through both. What was impossible for the mattress with two good sides is easy for this one.

(d) A quarter turn is no move of a rectangle. The mattress would lie across the bed and stand out by $(200 - 90)/2 = \qty{55}{cm}$ on each side. The shop means a half turn.
:::

::: answer exr:mtb-say-it-before
(a) After $R$: back, right, up. After $Q$: back, left, down. (b) After $Q$: front, left, down. After $R$: front, right, down. (d) 2.
:::

::: solution exr:mtb-say-it-before
(a) From above, against the clock, the corner at the front on the right goes to the back on the right. The height does not change. The half turn about the axis toward you exchanges left with right and up with down, and front stays front. So the sticker goes from back, right, up to back, left, down.

(b) The half turn brings it from front, right, up to front, left, down. Seen from above, front left goes to front right in a quarter turn against the clock. It ends at front, right, down.

(c) The box is a tall rectangle from the front and a square from above. At the start the dot is at the upper right corner of the front picture. In the picture from above, with the front edge at the bottom, it is at the lower right corner. At the end the sticker is at the back and below, so you see it in neither picture. From the front the ring is at the lower left corner. From above it is at the upper left corner.

(d) Use $(x, y, z)$ with $x$ to the right, $y$ away from you and $z$ up. $R$ makes $(-y, x, z)$, and then $Q$ makes $(y, x, -z)$. Do this twice, and $(x, y, z)$ is back. It is a half turn about a line that goes through the middle of the box and is parallel to a diagonal of its bottom.
:::

::: answer exr:mtb-find-the-error
(a) The box in the row Y and the column P. It should hold Z. (b) E 1, P and Q 3, X, Y and Z 2. (c) In 18 boxes, which makes 3 classes.
:::

::: solution exr:mtb-find-the-error
(a) In the row Y the move X stands twice, and Z is missing. In the column P the move X stands twice as well, and Z is missing. The column Q has each move once. So the box where the row Y and the column P meet is wrong, and it should hold Z.

(b) Read the diagonal: PP is Q and QQ is P, and PQ is E, so both have the order 3. XX, YY and ZZ are E.

(c) The row and the column of E give 11 boxes, P and Q give 4, and the three moves of order 2 with themselves give 3. That is 18, and $18/6 = 3$. The table is the one of ammonia with other names.
:::

## With more thought

::: answer exr:mtb-three-empty
(a) The rows are E A B C; A B C E; B C E A; C E A B. (b) The rows are E A B C; A E C B; B C E A; C B A E. (c) The order of a move can only be 1, 2 or 4.
:::

::: solution exr:mtb-three-empty
(a) The row of $A$ begins with $A$, $B$. The box $AB$ can hold $C$ or $E$. If it held $E$, then $AC$ would be $C$. But in the column of $C$ the first box holds $C$ already. So $AB = C$ and $AC = E$. The same argument for the column of $A$ gives $BA = C$ and $CA = E$.

In the row of $B$ the boxes $BB$ and $BC$ must hold $E$ and $A$. If $BC$ were $E$, the column of $C$ would hold $E$ twice, because $AC = E$. So $BB = E$ and $BC = A$. The last row follows: $CB = A$ and $CC = B$.

(b) The diagonal is $E$. The row of $A$ has $A$ and $E$, so $AB$ is $B$ or $C$. The column of $B$ has $B$ already. So $AB = C$, and the rest follows in the same way.

(c) The order of a move divides 4. If one move has the order 4, call it $A$ and call its square $B$. Then (a) is the table. If none has the order 4, then $A$, $B$ and $C$ have the order 2, and (b) is the table. There is no third case. The quarter turns of a square card belong to (a), and the mattress and water to (b).
:::

::: answer exr:mtb-d3-and-c3v
(a) Turning over about the line through place $k$ holds this place and exchanges the other two, as $\sigma_k$ does. (b) $E$; the two turns; the three half turns. (c) The half turns bring the back of the card up, and mirrors do not. (d) Nine. Missing are the mirror in the plane of the molecule and the two improper turns $S_3$, one for each way round.
:::

::: solution exr:mtb-d3-and-c3v
(a) The table was filled by reading the letters on the places. Each of the six moves of the card does to the letters what its partner of ammonia does. No two of the six do the same to the letters. So whoever reads only letters gets the same thirty-six results.

(b) The classes can be found from the table and nothing else. The tables agree, so the classes have 1, 2 and 3 moves again.

(c) A half turn is something that you can do with a real thing. It keeps a right hand a right hand. A mirror does not. The table cannot see this. It tells how moves fit together and not what they do to a hand. For Chapter 3 this is the point that counts: a molecule that has the first group and no other move has a hand, and one with the second has none.

(d) Both groups contain $E$, $C_3$ and $C_3^2$. Together they have $6 + 6 - 3 = 9$ moves. A half turn about the line through place 1, and then the upright mirror through the same line, is the mirror in the plane of the molecule. With the two turns it makes $S_3$ to both sides. That gives twelve.
:::

::: answer exr:mtb-square-card
(a) A line through corners always goes to a line through corners, and a line through sides to a line through sides. (b) No move carries the one kind to the other. (c) 1, 1, 2, 2, 2. (d) See the solution. (e) Read the two columns one after the other.
:::

::: solution exr:mtb-square-card
(a) Each move brings corners to corners. A quarter turn exchanges the two lines through corners, and it exchanges the two lines through sides. A mirror through corners keeps both lines through corners and exchanges the other two. A mirror through sides does the reverse.

(b) $QRQ^{-1}$ is the mirror on the line to which $Q$ carries the line of $R$. By (a) this is never a line of the other kind.

(c) $E$; the half turn; the two quarter turns, which a mirror exchanges; the two mirrors through corners; the two mirrors through sides. $1 + 1 + 2 + 2 + 2 = 8$, and 1 and 2 divide 8.

(d) Let one side of the card be toward you. Before and after, you see the card from its edge: a thin flat line as long as the side. About the middle line that runs away from you, the card stands upright in the middle of the motion, with its edge toward you: a thin upright line. About the middle line from left to right you see the full square. About a line through corners you see a diamond that is as wide as the side and about 1.4 times as high.

(e) Call the two moves $R$ and $S$. To find $P$ after $RS$, use $P(RS) = (PR)S$. The box $PR$ is in the column of $R$. Take the move that stands there as a row, and go to the column of $S$. Every move of the square is made of $R$ and $S$, so you get all columns. This is 16 boxes of 64.
:::

::: answer exr:mtb-boxes-of-sf6
(a) 2304 boxes, about 19 hours. (b) $P(RS) = (PR)S$. (c) 96 boxes, about 4 % of the table, in about 50 minutes. (d) With only $R$ you reach only the repeats of $R$.
:::

::: solution exr:mtb-boxes-of-sf6
(a) $48 \times 48 = 2304$. At two boxes in a minute these are 1152 minutes, or 19.2 hours.

(b) In the row of $P$ read the column of $R$. The move there is $PR$. Go to the row of this move, and read the column of $S$. The move there is $(PR)S$, and this is $P(RS)$.

(c) Two columns have $2 \times 48 = 96$ boxes, and $96/2304 = 4.2\,\%$. By hand this takes 48 minutes. All other columns follow by reading.

(d) From the column of $R$ you get the columns of $R^2$, $R^3$ and so on, until $E$ comes. No move of this molecule has an order above 6. So you would have six columns at most, and never 48.
:::

::: answer exr:mtb-three-moves-make-methane
(a) 1 stays, 2 goes to 3, 3 to 4, 4 to 2. A turn by one third. (b) An improper turn $S_4$: 1 goes to 4, 4 to 2, 2 to 3, 3 to 1. (c) The number can be divided by 3 and by 4. (d) Six. They hold atom 4.
:::

::: solution exr:mtb-three-moves-make-methane
(a) $\sigma_b$ sends 3 to 4 and 4 to 3, and then $\sigma_a$ sends 3 to 2 and 2 to 3. So 2 goes to 3, 3 goes to 4, and 4 goes to 3 and then to 2. Atom 1 stays. This is a $C_3$ about the bond of atom 1.

(b) $\sigma_c$ exchanges 1 and 4. So 1 goes to 4, 3 goes to 4 and then to 1, and 4 goes to 2 and 2 to 3 as before. All four atoms go round in one ring, and the fourth repeat is $E$. No turn of methane has the order 4, so it is an $S_4$.

(c) The order of each move divides the number of moves. So this number can be divided by 3 and by 4, and then by 12. It is 12 or 24. In the tree of methane there is only one subgroup with 12 moves, and it has only turns. But here are mirrors. So it is 24.

(d) None of the three moves atom 4. They are the three mirrors through the bond of atom 4. The moves that hold one atom are the six of ammonia.
:::

::: answer exr:mtb-four-cups
(a) Order 2 each, and yes. (b) 8. (c) No. (d) 16.
:::

::: solution exr:mtb-four-cups
(a) A cup that is turned over twice stands as before. For each cup it only counts how often it is turned, not when. So all steps change places.

(b) Each of the three steps is done or not done. That gives $2 \times 2 \times 2 = 8$ moves. They are all different: look at cup 1 for $A$, at cup 4 for $C$, and then at cup 2 for $B$.

(c) Each step turns two cups over. The number of cups that stand upside down changes by 2, by 0 or by −2. It is odd at the start and stays odd. It can never be 0. The one cup cannot be saved.

(d) With four cups there are $2^4 = 16$ moves at all, because each cup is turned or not. The eight moves of (b) are a subgroup of your new group. So its order can be divided by 8. It is more than 8, because the new step turns three cups, and it is 16 at most. So it is 16, and now every row of cups can be set right.
:::

::: answer exr:mtb-dancers
(a) 4 and 2. (b) 24 ways, and 8 of them can be reached. (c) Yes: ring three times, cross, ring. (d) All 24.
:::

::: solution exr:mtb-dancers
(b) The first dancer has four places to choose from, the next one three, then two, then one: $4 \times 3 \times 2 \times 1 = 24$. Ring is the quarter turn of a square. Cross holds the places 2 and 4 and exchanges 1 and 3: it is a mirror through two corners. Both are moves of the square, and the square has eight. A quarter turn and a mirror make all eight. Those who stand opposite at the start always stand opposite.

(c) This is the same figure from another side. Turn the ring back, do the cross, turn the ring forward. Turning back by one place is the same as going forward by three. In signs it is $RKR^{-1}$ with $R$ for ring and $K$ for cross.

(d) The new figure brings opposite dancers side by side, so it is not among the eight. The eight are a subgroup of the new group, so its order can be divided by 8. The new group is a subgroup of all 24, so its order divides 24. Between 8 and 24 there is no other such number. It is 24.
:::

## Harder

::: hint exr:mtb-own-way-back
The product $QR$ is a move of the group as well. What do you know about it?
:::

::: answer exr:mtb-own-way-back
(a) From $(QR)(QR) = E$ follows $QR = RQ$. (b) Any two different moves besides $E$ make a subgroup of four. (c) Water, the mattress, the cups, the brick. The reverse is false.
:::

::: solution exr:mtb-own-way-back
(a) $QR$ is its own way back. But the way back of "first $R$, then $Q$" is $R^{-1}Q^{-1}$, and this is $RQ$ here. So $QR = RQ$.

(b) If there are more than two moves, take two different ones, $Q$ and $R$, both not $E$. Then $QR$ is a fourth one. It is not $E$, because $R$ is not the way back of $Q$. It is not $Q$ and not $R$, because neither of the two is $E$. The four moves $E$, $Q$, $R$, $QR$ are closed: the order does not count, and each is its own way back. So they are a subgroup of four, and 4 divides the order of the group.

(c) The reverse is false. The propeller has $E$, $C_3$ and $C_3^2$. No order counts there, and $C_3$ is not its own way back.
:::

::: hint exr:mtb-two-groups-of-eight
If two tables agree up to the names, then partners have the same order. So count the moves of the order 2.
:::

::: answer exr:mtb-two-groups-of-eight
(a) The flat drawing of a square has five moves of the order 2. A brick, with its mirrors, has seven. (b) A windmill with four bent blades, cut from flat card with two equal sides, has three. (c) The brick and the windmill.
:::

::: solution exr:mtb-two-groups-of-eight
(a) The square has $E$, two quarter turns of the order 4, the half turn and four mirrors. That makes five of the order 2. The brick has $E$, three half turns, three mirrors and the inversion. All seven are their own way back. Partners would have the same order, so there can be no pairing.

(b) The windmill has four turns. The mirror in the plane of the card fits too. After each turn you can do this mirror: that gives the mirror itself, the inversion, and an $S_4$ each way round. The orders are 1 once, 2 three times (the half turn, the mirror, the inversion) and 4 four times.

(c) For the brick use @exr:mtb-own-way-back. For the windmill, all turns are about one axis, and the mirror across it changes places with each of them. In the square the order counts for a quarter turn and a mirror.

There is more to find. Allene has eight moves too, and two of them are $S_4$. Its table agrees with the one of the square: two moves of the order 4 and five of the order 2. Different things can have the same table.
:::

::: hint exr:mtb-classes-do-not-overlap
For (b) solve $S = QRQ^{-1}$ for $R$. For (c) put the one line into the other, and use the way back of a product.
:::

::: answer exr:mtb-classes-do-not-overlap
(a) Take $Q = E$. (b) Take $Q^{-1}$. (c) Take the product of the two moves. (d) Closed in (c), way back in (b), and $E$ in (a).
:::

::: solution exr:mtb-classes-do-not-overlap
(a) $ERE^{-1} = R$.

(b) From $S = QRQ^{-1}$ follows $Q^{-1}SQ = R$. This has the form that we need, with $Q^{-1}$ in the place of $Q$. The way back of $Q^{-1}$ is $Q$.

(c) Let $S = QRQ^{-1}$ and $T = PSP^{-1}$. Then $T = PQRQ^{-1}P^{-1} = (PQ)R(PQ)^{-1}$.

(d) Let the class of $R$ and the class of $T$ share the move $S$. Take any move of the class of $T$. It belongs together with $T$, $T$ belongs together with $S$ by (b), and $S$ with $R$. By (c) it belongs together with $R$. So the class of $T$ lies inside the class of $R$. The same argument the other way round shows that both are equal. By (a) no move is left out.

The group is closed: this was used for $PQ$ in (c). Each move has its way back: this was used in (b). And (a) needs $E$. These are three of the four sentences of @def:mtb-group. The fourth one, about brackets, was used in each line in which we moved a bracket.
:::
