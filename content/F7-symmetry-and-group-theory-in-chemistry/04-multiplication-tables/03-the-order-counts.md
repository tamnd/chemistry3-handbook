---
title: The order counts
---

With numbers, three times five is five times three, and nobody ever has to ask. With moves you have to ask. The good news is that the table answers for all pairs at once.

## Eighteen and eighteen {#sec:mtb-order-counts}

Fold the table of ammonia in your mind along its diagonal, from the upper left to the lower right corner. The box of "$Q$ after $R$" then falls on the box of "$R$ after $Q$". If both hold the same move, the order does not count for this pair. We put a mark into these boxes.

::: figure fig:mtb-same {fig=f7-04-same-or-not-same width=0.85}
The table of ammonia once more. A filled box means that the two moves give the same in both orders. In the other boxes the order counts.
:::

Count the marks. The row and the column of $E$ have eleven. The two turns with each other and with themselves have four. Each mirror with itself has one, together three. That makes 18 of 36, one half. In the other half stand all pairs of a turn and a mirror, and all pairs of two different mirrors.

So neither "the order counts" nor "the order does not count" is a law. It is a question to ask of each pair. Some answers come without the table:

- Two turns about the same axis can always change places. A third and then a sixth of a round is a half round, and so is a sixth and then a third.
- $E$ changes places with everything, and so does each move with itself and with its own way back.
- Two mirrors change places when they stand at 90°. At 60° one order gives the turn by 120° against the clock, and the other gives it with the clock.

A group in which *all* pairs can change places has a table that does not change when you fold it. The four moves of water make such a table, and you will write it down in @exr:mtb-water-table.

::: figure fig:mtb-error-order {fig=f7-04-error-order-does-not-count width=1}
The same two moves of a card in both orders. Two turns on one axis end in the same picture. A turn and a mirror do not.
:::

::: pitfall pit:mtb-exchange (Two moves can always be exchanged)
The slip is an easy one, because we write moves next to each other like numbers. Then the hand writes $C_3\sigma_1C_3 = C_3^2\sigma_1$ before the head has looked. Do it with the card. The left side is $\sigma_1$, and the right side is $\sigma_2$.

You may exchange two neighbours only after you have asked this pair. What you may always do is to put a way back beside its move, on both ends of both sides.
:::

## How often until it is back {#sec:mtb-order-of-move}

Take one move and repeat it: once, twice, three times. A molecule has only so many moves, so at some point one of them must come up again, and the first to come up again is $E$. The number of times until $E$ comes is the *order of the move*. A turn by one third has the order 3. A mirror has the order 2. $E$ itself has the order 1.

You know the word from the axes. An axis of the order $n$ carries a turn of the order $n$. But look: the turn by 180° on an axis of order four has the order 2, because two of them are a full round. The order belongs to the move and not only to its axis.

The order of a move is what the owner of the mattress wants to know. If one move could show all four positions, then $E$ would come up at the fourth time and not before. The question on the first page is this one: *does a mattress have a move of the order 4?*

## The mattress {#sec:mtb-mattress}

::: figure fig:mtb-mattress-table {fig=f7-04-mattress-table width=0.85}
The sixteen boxes of a mattress. Look at the diagonal from the upper left to the lower right.
:::

::: example ex:mtb-mattress (No best move for a mattress)
A mattress with two equal sides is a brick (@fig:kal-cube). As a thing that you can lift and lay down again, it has four moves: $E$ and three half turns. The $x$ axis runs along the mattress, from the feet to the head, and the $z$ axis stands upright.

- $C_2(x)$: roll it over its long edge, as you turn a pancake. Head stays head, and the lower side comes up.
- $C_2(y)$: turn it over from head to foot. Both change.
- $C_2(z)$: leave it flat and turn it round. The head goes to the feet, and the same side stays up.

*Fill the table.* Each of the three done twice is $E$. Two different ones make the third: roll it, then turn it round flat. The upper side is now below, and the head is at the feet, which is what $C_2(y)$ does. You get the same in the other order.

*Read the diagonal.* Four times $E$. So $E$ has the order 1, and the other three have the order 2. No move has the order 4.

*The answer.* Whichever move you choose and stick on the bed, it shows you two positions and never the other two. This is not a lack of cleverness. It is in the table.
:::

::: figure fig:mtb-mattress-walk {fig=f7-04-mattress-walk width=1}
One move, repeated. In each of the three rows only two of the four positions come up. In the last row two moves take turns, and all four come up.
:::

Do not go away without help. Two moves that take turns do it: roll it in spring, turn it from head to foot in autumn, roll it in the next spring, turn it from head to foot in the next autumn. From the start you come to the positions $C_2(x)$, $C_2(z)$, $C_2(y)$ and back to $E$. So the note on the bed needs two moves and the two seasons. (Some mattresses have only one side to lie on. For these see @exr:mtb-one-sided-mattress.)

A heavy mattress needs two people, whatever the table says.

## The card that can do it {#sec:mtb-square-card}

Now take a square card with a plus sign on one side only, and lay it into a square frame with the sign up. The back is blank, so it must stay below. The card has four positions, as the mattress has. Turn it by a quarter. Do it again, and again, and again.

::: figure fig:mtb-plus-cards {fig=f7-04-plus-sign-cards width=1}
A square card with a plus sign on one side and a dot at one corner. A quarter turn, repeated, goes through all four positions.
:::

Four moves and four moves, and two different tables. In one of them $E$ fills the diagonal. In the other one it stands there only twice, for $E$ and for the half turn. So the number of moves does not tell you which group you have. The table does. There are no other tables with four moves than these two, up to the names of the moves. (You find out why in @exr:mtb-three-empty.)

Can you see from a table whether two groups are "the same"? Give each move of the one a partner in the other. If the two tables then agree box by box, the groups differ only in the names. The mattress and the molecule of water have such partners, although a mattress has three half turns, and water has one half turn and two mirrors. The orders of the moves must then agree as well. So if one group has a move of order 4 and the other has none, you can stop looking.

::: figure fig:mtb-order-check {fig=f7-04-check-order-of-a-move width=0.85}
For the check: the eight moves of a square on the table, four turns and four mirrors.
:::

::: check chk:mtb-order
1. Give the order of each of the eight moves in @fig:mtb-order-check.
2. A move $R$ has the order 6. Which orders have $R^2$, $R^3$ and $R^4$?
3. In a table the order counts for some pair. How many moves of this pair can be $E$?
4. Your friend sells beds and writes: "Turn it round flat in spring, and roll it in autumn." Does this go through all four positions?
:::
