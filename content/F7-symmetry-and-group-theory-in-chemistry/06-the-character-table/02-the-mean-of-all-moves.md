---
title: The mean of all moves
---

A potter puts an uneven lump of clay on the wheel. While it turns, the hand feels each side of the lump in turn, and the bumps wear down. At the end the pot is round about the axis. What was high on one side only has gone. What was high all the way round is still there. In this section you do the same with the six moves of ammonia. The result is the most useful fact of the volume, and it takes four lines to prove.

## Add up what the moves make {#sec:chr-mean}

Take something that you can add: an arrow, or a pattern of numbers on the atoms. Let each move of the group act on it. You get as many pictures as there are moves. Add them, and divide by their number $h$:
$$ \text{mean} = \frac{1}{h}\sum_R \mathsf{D}(R)\,\mathbf{v} . $$ {#eq:chr-mean}
The sign $\sum_R$ says: go through all moves $R$, and $E$ is one of them.

::: example ex:chr-three-arrows-zero (Three arrows at 120°)
*The question.* An arrow of length 1 points at the angle $\alpha$. Add it to its pictures after $C_3$ and $C_3^2$.

*By walking.* Lay the three arrows tip to tail. Each is turned by 120° against the last one, and all are equally long. You walk round a triangle with three equal sides, and you end where you began. The sum is zero, for each $\alpha$ and each length.

*With numbers.* For $\alpha = 20°$ the parts along $x$ are $\cos 20° = 0.940$, $\cos 140° = -0.766$ and $\cos 260° = -0.174$. Their sum is 0.000. The parts along $y$ are 0.342, 0.643 and −0.985, and their sum is 0.000 too.

*Was this your guess?* Many expect a short arrow that is left over. But which way should it point? No direction in the plane is better than the two others.
:::

That last question is the whole idea. If something were left over, a turn by 120° would have to leave it as it is. In the plane no arrow can do that.

::: figure fig:chr-mean-arrow {fig=f7-06-mean-of-an-arrow width=1}
An arrow that stands at a slant in ammonia, and its six pictures. The parts across cancel. What is left of the arrow stands on the axis.
:::

In space something *can* be left. An arrow at a slant has a part along the axis, and all six moves leave this part as it is. The mean keeps it and wipes out the rest. You have found again, in one line, why ammonia can have a dipole along its axis and none across it (Chapter 3).

Now patterns on the three hydrogen atoms. Give them any three numbers $a$, $b$, $c$. Each number visits each place equally often. So after the mean each atom has $(a + b + c)/3$.

::: figure fig:chr-survives {fig=f7-06-what-survives-the-mean width=1}
Three patterns before and after the mean of all moves. Of the first everything is left, of the second its even part, of the last nothing.
:::

The pattern (1, 1, 1) stays as it is. The pattern (3, 0, 0) becomes (1, 1, 1). The pattern (2, −1, −1) becomes (0, 0, 0). What survives is the even part, the one that no move changes.

## Why it is so, for each group {#sec:chr-why-mean}

You have seen three cases. Here is the reason, and it does not use ammonia at all.

::: derivation der:chr-mean-is-fixed (What is left of the mean, no move changes)
Let $\mathbf{m}$ be the mean of @eq:chr-mean. Do one more move $Q$ to it.

1. $Q$ acts on each picture in the sum: $\displaystyle \mathsf{D}(Q)\,\mathbf{m} = \frac{1}{h}\sum_R \mathsf{D}(Q)\,\mathsf{D}(R)\,\mathbf{v}$.
2. The matrices multiply as the moves (@eq:mtx-product): $\displaystyle \phantom{\mathsf{D}(Q)\,\mathbf{m}} = \frac{1}{h}\sum_R \mathsf{D}(QR)\,\mathbf{v}$.
3. Let $R$ run through all moves. Then $QR$ runs through the row of $Q$ in the table of moves. In a row each move stands once (@prop:mtb-each-once). So the sum has the same members as before, only in another order.
4. The order in a sum does not matter. So $\mathsf{D}(Q)\,\mathbf{m} = \mathbf{m}$.

This holds for each $Q$, for each $\mathbf{v}$ and for each finite group.
:::

::: lean der:chr-mean-is-fixed
**A computer checked this.** Lean checked the four lines for each finite group and for each set of matrices that multiply as the moves do. It also checked @prop:chr-mean-is-zero: if zero is the only pattern that all moves leave as it is, then the mean of each pattern is zero.
:::

::: figure fig:chr-order-only {fig=f7-06-order-of-the-sum-only width=1}
Six people hold hands in a circle and change their places. Each move sends each of them to a new place. Who stands in the circle has not changed.
:::

::: proposition prop:chr-mean-is-zero (The mean wipes out what does not stay)
The mean over all moves is something that no move changes. If a set of matrices has nothing that all moves leave as it is, except zero, then the mean is zero, whatever you begin with.
:::

The second sentence follows from the first. The mean is left as it is by all moves. If only zero can do that, the mean *is* zero.

::: figure fig:chr-four-lines {fig=f7-06-proof-in-four-lines width=1}
The proof again, as four pictures. The only thing that it needs is the rule "each move once".
:::

*This is proved.* It is proved for water, for benzene, for a soccer ball and for groups that no molecule has. No table was needed, and no check on examples. If you keep one line of this chapter, keep this one.

## The first consequence: sums of numbers {#sec:chr-sum-of-a-row}

If the mean of each arrow is zero, then the matrix that makes the mean is zero:
$$ \frac{1}{h}\sum_R \mathsf{D}(R) = 0 . $$
When is this so? A row cannot be cut. If it held something that all moves leave as it is, this something would be a block of its own, and the row would be the row of ones. So each other row holds nothing that stays, and its mean is a matrix of zeros. Such a matrix has the sum zero on its diagonal. In short, for each row except the row of ones, *the characters of all moves add up to zero*.

Test it with the wheel: three times 1 and three times −1. Test it with the pair: 2 for $E$, −1 for each of the two turns, and 0 for each of the three mirrors, $2 - 2 + 0 = 0$. You must count each move, and not each class. The column of the mirrors stands for three moves.

::: figure fig:chr-signs {fig=f7-06-mean-of-a-row-of-signs width=1}
The six numbers of each row, one for each move. Two of the rows add up to zero, and the row of ones adds up to six.
:::

The row of ones is the exception. Whatever has this row *is* left as it is by all moves, and the mean keeps it whole. Its sum is $h$.

And a mixture? Take the three atoms with their sums 3, 0 and 1. The six numbers are 3, 0, 0, 1, 1, 1, and their mean is $6/6 = 1$. There is one pattern that no move changes, the pattern (1, 1, 1). In @exr:mtx-sf6-arrows you added 48 numbers for sulfur hexafluoride and divided by 48, and the result was 1. We said that this was no accident. The 1 counts one pattern: all six fluorine atoms go outward together. In Chapter 7 you will prove that the mean always counts these patterns.

::: pitfall pit:chr-classes-count (Forget the size of a class)
"$2 - 1 + 0$ is 1 and not zero, so the rule is wrong." The sum goes over the *moves*. There are two turns, and each brings −1. In front of each class stands its size. Take it into each sum from now on. This is a frequent reason for a fraction where a whole number should stand.
:::

::: figure fig:chr-does-survive {fig=f7-06-check-does-it-survive width=1}
For the check: five patterns on the three hydrogen atoms.
:::

::: check chk:chr-mean
1. Which patterns in @fig:chr-does-survive have a mean that is not zero? Write the mean for each.
2. For water, somebody finds a set with the four numbers 1, −1, −1, −1. Can that be the numbers of a row? Use the sum.
3. Water has four moves. What is the mean of the arrow (2, 3, 5) in space? The axis is $z$.
4. In line 3 of the proof, what would go wrong if two moves $R$ gave the same $QR$?
:::
