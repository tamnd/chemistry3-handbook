---
title: Why no five
---

Go back to the eight patterns of @fig:wlp-walls and look for turns. You find half turns, thirds, quarters and sixths. Now try to draw an endless pattern with a turn by a fifth. Take your time with it. Many people have tried, and it looks as if it could work: one star, five stars round it, five more round each of these. Then the stars begin to run into each other. Is this bad luck, or is there a reason?

## A turn makes new steps out of old ones {#sec:wlp-turned-step}

Suppose that a pattern has a step, and also a turn by 72° about some point. Do three moves one after the other: the turn backwards, the step, the turn forwards. Each of the three brings the pattern onto itself, so all three together do it as well. What is the result? Follow the page. The first move turns it by −72°, the last one turns it back by 72°, and in the end nothing is turned. The page has only been pushed. The push is the old step, but in a direction that is turned by 72°.

So *a turned step is again a step*. If the lattice has a turn, the turn carries steps to steps. (This is the reason for the warning at the end of the last section: a turn of the pattern is always a turn of its lattice too, about any of its points.)

That is all we need. Now take a shortest step, and turn it four times.

::: example ex:wlp-five-is-too-short (A step that is too short)
*What we suppose.* The pattern has a turn of order 5, and its shortest step has the length 1.

*Turn it.* By the sentence above there are five shortest steps, 72° apart, like the arms of a starfish (@fig:wlp-short-step). Two of them that are not neighbours have 144° between them.

*Add these two.* Two steps, one after the other, are again a step. How long is it? Two arrows of length 1 with the angle $\varphi$ between them add to an arrow of length $2\cos\tfrac{\varphi}{2}$. Here this is $2\cos 72° = 0.618$.

*But then* there is a step of length 0.618, and we had said that the shortest one has the length 1. Both cannot be true. So a pattern with a lattice has no turn of order 5.

*Go on for a moment.* With the new step you can play the same game: 0.618 times 0.618 is 0.382, then 0.236, and so on. The steps get shorter without an end. The pattern would have to be equal to itself after steps as small as you like, and then nothing in it could be larger than a dot.
:::

::: figure fig:wlp-short-step {fig=f7-13-shortest-step-turned width=1}
A shortest step, its four turned copies, and the sum of two of them. The sum is shorter than the shortest.
:::

What about the other orders? Do the same with each of them, and look for the shortest sum of two turned steps (@fig:wlp-order-length). For order 3 and order 6 the shortest sum has the length 1, as long as the step itself. For order 4 it is 1.414. These three are at peace. For 5 and for each order above 6 there is a sum that is shorter than 1. All of them are out.

::: figure fig:wlp-order-length {fig=f7-13-order-against-length width=1}
The length of the shortest sum of two turned steps, for the orders 3 to 12. The shortest step itself has the length 1.
:::

From order 7 on you see it without any numbers. Seven arrows round a point are so close together that the tips of two neighbours are nearer to each other than to the middle. The arrow from the one tip to the other is then a step that is too short.

## The same thing with four numbers {#sec:wlp-whole-numbers}

The argument with the shortest step is good for the eyes. There is a second one that is even shorter, and it uses what you built in Chapter 5. It also works in space, without a change.

::: derivation der:wlp-only-five-orders (Only five orders)
Take a turn that brings a flat lattice onto itself. Write it as a matrix, but not in centimetres along $x$ and $y$. Use the two steps $\mathbf a$ and $\mathbf b$ as the axes. The first column says where $\mathbf a$ goes (@der:mtx-columns). It goes to a step of the lattice, and each step is $m\,\mathbf a + n\,\mathbf b$ with whole numbers. The same is true for the second column. So **all four numbers of the matrix are whole**, and the sum of the diagonal is a whole number.

In centimetres the same turn by the angle $\theta$ has the sum $2\cos\theta$. The sum of the diagonal does not depend on the axes (@der:mtx-trace-stays). So
$$ 2\cos\theta \text{ is a whole number.} $$ {#eq:wlp-whole}
A cosine lies between −1 and 1. There are only five whole numbers between −2 and 2:

| $2\cos\theta$ | 2 | 1 | 0 | −1 | −2 |
| ------------ | ------ | ------ | ------ | ------ | ------ |
| $\theta$ | 0° | 60° | 90° | 120° | 180° |
| order | 1 | 6 | 4 | 3 | 2 |

: The turns that a lattice allows.

This is the **crystallographic restriction**. A lattice allows turns of order 1, 2, 3, 4 and 6, and no others.
:::

::: lean der:wlp-only-five-orders
**A computer checked this.** Lean checked that $2\cos\theta$ is a whole number between −2 and 2, and that the order of the turn is 1, 2, 3, 4 or 6. One thing went in as it is: in the steps of the lattice the turn has a matrix of whole numbers, and with other axes this matrix is the turn by the angle $\theta$.
:::

::: figure fig:wlp-whole {fig=f7-13-whole-numbers-in-the-matrix width=1}
A turn by 60°, written in centimetres and written in the steps of a hexagonal lattice. The numbers differ. The sum of the diagonal is 1 in both.
:::

::: example ex:wlp-whole-numbers-only (Which orders give a whole number?)
| Order $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 10 | 12 |
| ---------------- | --- | --- | --- | --- | ----- | --- | ----- | ----- | ----- | ----- |
| $2\cos(360°/n)$ | 2 | −2 | −1 | 0 | 0.618 | 1 | 1.247 | 1.414 | 1.618 | 1.732 |

: The sum of the diagonal for a turn by one part in $n$.

*Read the table.* Only five columns have a whole number. From order 7 on the angle is below 60°, so the sum lies between 1 and 2 and never meets a whole number again. You need not try the orders above 12.

*A check in the other direction.* For order 6 we need a matrix with whole numbers. Take steps with 120° between them. The turn by 60° sends $\mathbf a$ to $\mathbf a + \mathbf b$ and $\mathbf b$ to $-\mathbf a$. The columns are $(1, 1)$ and $(-1, 0)$, the diagonal is 1 and 0, and the sum is 1.
:::

In space a turn has one more number on the diagonal, the 1 of its own axis. Whole numbers minus 1 are whole numbers, so nothing changes: a crystal with a lattice has turns of order 1, 2, 3, 4 and 6 only. The improper turns lose a 1 in place of winning it. Their turning part has the same five orders.

## Pentagons on the floor {#sec:wlp-pentagons}

Now to your prediction. The corner of a regular pentagon has 108°. Three of them round one point fill 324°, and a gap of 36° is left. A fourth one does not go in (@fig:wlp-pentagons). You could also let a corner meet the straight side of another tile. Then 180° are to be filled, one pentagon takes 108°, and the 72° that remain are too narrow for a second one. So the answer is no. A floor of regular pentagons always has gaps.

::: figure fig:wlp-pentagons {fig=f7-13-pentagons-leave-gaps width=1}
Three pentagons round a point leave a gap of 36°. On the right a floor of pentagons that repeats, with its gaps in grey.
:::

Do not mix this up with the crystallographic restriction. They are two different sentences. The picture on the right shows pentagons that lie in a perfect order with steps. What it cannot have is a turn by 72° that brings the *whole floor* back. Each tile has its fivefold turn, and the floor has none. With tiles that have five sides but are not regular, you can even close the gaps. Draw a square with a roof on it, like the house of a small child: such tiles cover a floor.

It is the same with molecules. The five-sided rings of ferrocene keep their shape when they go into a crystal. The turn by 72° is a move of the ring, and no move of the crystal. **The restriction speaks of the whole pattern, and not of the pieces in it.**

::: figure fig:wlp-check-eight {fig=f7-13-check-order-eight width=1}
For the check: a floor of octagons and small squares. Point A is the middle of an octagon, and B is the middle of a square.
:::

::: check chk:wlp-five
1. In @fig:wlp-check-eight each octagon has a turn by 45°. Why has the floor none? Which turn does it have about A, and which about B?
2. A friend finds a matrix with whole numbers and the sum 3 for a "turn" of a lattice. What do you say?
3. In which line of the argument with the shortest step did we use that there *is* a shortest step?
4. A crystal of a protein holds rings of five equal molecules. Is this against the restriction?
:::
