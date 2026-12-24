---
title: Do one, then the other
---

Lay a triangle of card on the table, with three equal sides, and write a letter into each corner: a, b and c. It stands for the three hydrogen atoms of ammonia, seen from the side where the nitrogen atom is. The letters are our secret. For ammonia they do not exist, but without them you would see nothing happen.

## Places and corners {#sec:mtb-places}

Before you move anything, separate two things that are easy to mix up. The table has three *places*, and we give them the numbers 1, 2 and 3. Place 1 is on the right. Places 2 and 3 follow against the clock. The numbers are written on the table, and they never move. The letters are written on the card, and they travel.

::: figure fig:mtb-places {fig=f7-04-corners-named-in-the-room width=1}
Left: the places 1, 2, 3, the axis and the three mirror lines belong to the table. Right: the card has turned by one third. The letters have moved, and the numbers and the lines have not.
:::

The mirrors belong to the table too. The first mirror, $\sigma_1$, stands on the line through place 1. It stands there also when the corner b has come to place 1. So "do $\sigma_1$" means: what lies on place 1 stays, and what lies on the places 2 and 3 is exchanged, whichever letters these are. In the same way $\sigma_2$ holds place 2 and $\sigma_3$ holds place 3.

You can do a mirror with a card, almost. Take hold of the corner on place 1 and turn the card over, with its back up. If each corner has its letter on both sides, you now see from above what the mirror would show. For the letters on the places this is all we need. (That turning over and mirroring are two different moves in space is a point for @exr:mtb-d3-and-c3v.)

::: definition def:mtb-product (The product of two moves) {lean="none: a definition, with nothing to prove"}
Do a move $R$, and then a move $Q$. The one move that takes the thing from the same start to the same end is the *product* of the two, and we write it $QR$. The move that is done *first* stands on the *right*.
:::

Why on the right? The thing that is moved stands to the right of the signs, as the number stands in $\sin x$. In $QR$ the letter $R$ is next to the thing, so it acts first. Read it as "$Q$ after $R$". This looks the wrong way round for a day or two. In Chapter 5 the moves become squares of numbers, and those stand in this order as well.

## A turn and a mirror {#sec:mtb-first-box}

Now do it. Step through @fig:mtb-do-two with your own card beside it, and write down the letters on the places 1, 2, 3 after each step.

::: figure fig:mtb-do-two {fig=f7-04-do-one-then-the-other width=1}
Two moves and their product, on the table with its three places. Above: first the turn by one third, then the mirror through place 1. Below: the same two in the other order.
:::

::: example ex:mtb-turn-then-mirror (Turn and mirror, in two orders)
At the start a, b, c lie on the places 1, 2, 3. We write this as a b c.

*First the turn.* $C_3$ carries what lies on 1 to 2, from 2 to 3, and from 3 to 1. Now it reads c a b. Then $\sigma_1$: the card on place 1 stays, and 2 and 3 are exchanged. It reads c b a.

Which single move makes c b a from a b c? The corner b is at its place 2, and a and c have changed places. This is the mirror through place 2. So
$$ \sigma_1 C_3 = \sigma_2 . $$

*First the mirror.* $\sigma_1$ gives a c b. Then the turn carries a from 1 to 2, c from 2 to 3, and b from 3 to 1. It reads b a c. Here c is at its place, so
$$ C_3\,\sigma_1 = \sigma_3 . $$

The ends are different. If you wrote "yes" at the end of the last page, you are in good company, and @sec:mtb-order-counts is for you.
:::

Notice what the example did not need: no angle was computed and no rule was looked up. You read the result from the card. Do that each time, until the table is full. A rule that you learn by heart for this will let you down at the next molecule, but the card will not.

## Thirty-six boxes {#sec:mtb-table}

Six moves can be first and six can be second. That makes thirty-six pairs. We put them into a table. The *column* tells which move is done first, and the *row* tells which one follows. In the box stands the product, row times column. (Some books do it the other way round. Look at the box for a turn and a mirror before you trust a table from elsewhere.)

One row costs nothing. When $E$ is the second move, nothing follows, and the box repeats the head of the column. The column of $E$ is just as easy.

::: figure fig:mtb-first-row {fig=f7-04-fill-the-first-row width=0.85}
The table at the start. The row and the column of "do nothing" are full before you begin. The two boxes from the example are filled as well.
:::

Twenty-three boxes are left. The turns among themselves are quick: a third and a third are two thirds, and two thirds and one third are a full round. Then come the mirrors. A mirror done twice is $E$. Two different mirrors stand at 60° to each other, so by @prop:kal-two-mirrors they are a turn by 120°, from the first toward the second. For the rest, take the card.

::: figure fig:mtb-fill {fig=f7-04-fill-the-table-of-ammonia width=1}
The table of the six moves of ammonia, filled in four steps: with $E$, the turns among themselves, a turn and a mirror, and two mirrors.
:::

Now lean back and look at the full table. In thirty-six boxes stand only the six moves with which you began. No seventh move has appeared. You could go on for ever, do one move after another, and you would never leave this list. This could have been different, as you will see in the next section.

::: figure fig:mtb-colours {fig=f7-04-table-with-colours width=0.85}
The same table with turns and mirrors in two shades. It falls into four blocks. "Do nothing" counts as a turn, by 0°.
:::

The shades show a second thing. A turn after a turn is a turn. A mirror after a mirror is a turn as well. A turn and a mirror make a mirror, in both orders. It is the same pattern as with the signs of numbers: plus times plus is plus, minus times minus is plus, and plus times minus is minus. A mirror exchanges left and right, two mirrors exchange them back, and a turn leaves them as they are. Keep this pattern in mind. In Chapter 6 you meet it again as a row of the numbers 1 and −1.

::: figure fig:mtb-two-in-space {fig=f7-04-ammonia-two-moves width=1 interactive=ammonia-two-moves}
The same two moves on the molecule in space. One hydrogen atom has a mark, which a real one has not. Choose two moves and do them one after the other. Then exchange them, and look where the mark ends.
:::

::: figure fig:mtb-three-boxes {fig=f7-04-check-three-boxes width=0.85}
For the check: three boxes are empty.
:::

::: check chk:mtb-one-then-the-other
1. The letters lie as a b c. You do $\sigma_3$. What do you read now? Which move brings them back?
2. In @fig:mtb-three-boxes three boxes are empty. Fill them with the card. Then look for a way to fill them without the card.
3. The card lies as c a b, and you do $\sigma_1$. A friend says: "The corner a stays, because $\sigma_1$ is the mirror of a." What is wrong?
4. Which move is $C_3\,C_3^2\,\sigma_2$? Which one is done first?
:::
