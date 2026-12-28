---
title: Zero, unless
---

Before we speak of light, let us push a child on a swing. This is about the same problem, and here you can feel the answer in your arms.

## A push that comes to nothing {#sec:see-push}

You stand behind the swing. Each time the child moves away from you, you push. The swing goes higher and higher. Now do it badly. Push with the same force, but keep pushing for the whole time, on the way forward and on the way back. While the swing moves away, your push gives it something. While it comes back, the same push takes this away again. After one full swing the sum is zero (@fig:see-push).

::: figure fig:see-push {fig=f7-09-push-with-and-against width=1}
Two ways to push a swing. Below each of them stands what the swing gains in each piece of its way: plus where push and way agree, minus where they are against each other.
:::

The second push was not weak. It was as strong as the first one. What makes the sum zero is a *pairing*. For each piece of the way with a plus there is another piece, with the same length, with a minus. You did not need to know how hard you pushed or how heavy the child is. You needed only to find the partner of each piece.

This is the whole trick of the chapter. The moves of a molecule are the best finders of partners that there are.

## Each plus has its minus {#sec:see-plus-minus}

Put a square on the table with its middle at zero, and let its sides run from −1 to 1. Give each point of the square a number, for example its $x$. Points on the right have positive numbers, points on the left negative ones. Now add up the numbers of all points, each times its little piece of area. This sum is an integral, as in Volume F1 (@def:are-integral), only over an area in place of a line.

What is it? Use the mirror that exchanges left and right. It carries each point to a partner whose number is the same with the other sign. So the two cancel. And as every point has such a partner, everything cancels. The integral is zero.

::: figure fig:see-partners {fig=f7-09-plus-has-its-minus width=1}
Four patterns on a square: orange is plus and blue is minus. For three of them a move of the square carries each plus to a minus. For the fourth no move does it.
:::

Look at the others in @fig:see-partners. The pattern $xy$ has two corners with plus and two with minus, and the mirror between left and right exchanges them. The sum is zero again. For $x^2 - y^2$ this mirror is no help. It carries plus to plus. But the square has more moves. Turn it by 90°, and $x^2$ goes over to $y^2$. The whole pattern changes its sign. Zero! One good move is enough. It does not matter that other moves find nothing.

The last pattern is $x^2$. It is positive nearly everywhere, and here no move can help. The sum is not zero.

A curve on a line shows the same thing in the way of Volume F1 (@fig:see-area). The odd curve has as much below the axis as above it.

::: figure fig:see-area {fig=f7-09-integral-as-an-area width=1}
An odd curve and an even one. The mirror at zero carries the areas of the first one to areas with the other sign.
:::

## One sentence {#sec:see-one-sentence}

Must you try all moves each time, and look for a good one? No. The table of characters has done it. Take the pattern and ask what it is made of, as you did with the arrows on the atoms. If it changes its sign under some move, or if it is one of a pair that the moves mix, it belongs to a row other than the first one. In the first row all characters are 1. It is the row of things that no move changes.

::: proposition prop:see-zero-unless (The zero integral)
**The integral is zero unless the product under it contains the row that no move changes.** **If it does contain this row, symmetry says nothing on the size.**

The integral must go over a region that every move carries onto itself, as all of space, or the square of this section. This is the **rule of the zero integral**.
:::

::: lean prop:see-zero-unless
**A computer checked this.** Lean checked the first sentence for each finite group. Take the product and all its pictures under the moves. If zero is the only function made from them that no move changes, then the integral of the product is zero. That the integral has the same value for a function and for its picture went in as it is. This is why the region must go onto itself.
:::

Where does it come from? Let $I$ be the integral of a pattern $f$. Do a move with the pattern. The region comes to lie on itself, so nothing is lost and nothing is added, and the integral is still $I$. This is true for each of the $h$ moves. So add up all $h$ moved patterns and divide by $h$. The integral of this *mean pattern* is $I$ as well. But the mean pattern does not change under any move, because a further move only changes the order of the sum. It is the part of $f$ that lies in the first row. If $f$ has no such part, the mean pattern is zero at each point, and with it the integral.

Try it with $x^2$. The square has eight moves in its plane. Four of them leave $x^2$ as it is, and four turn it into $y^2$. The mean pattern is $\tfrac12(x^2 + y^2)$. Nothing in it can cancel, but we have not computed its size. We only know that the door is open.

::: example ex:see-six-integrals (Six integrals over a square)
*The question.* The square goes from −1 to 1 in both directions. Which of the integrals over $x$, $xy$, $x^2 - y^2$, $x^2$, $x^2y^2$ and $xy\,(x^2 - y^2)$ must be zero?

*Look for a move that changes the sign.*

| Pattern | A move that finds the partners | Integral |
| ------------------ | --------------------------------- | ---------------- |
| $x$ | the mirror between left and right | zero |
| $xy$ | the same mirror | zero |
| $x^2 - y^2$ | the turn by 90° | zero |
| $x^2$ | none, it contains $\tfrac12(x^2 + y^2)$ | open |
| $x^2y^2$ | none, no move changes it | open |
| $xy\,(x^2 - y^2)$ | the mirror between left and right | zero |

: The six patterns and their partners.

*Now compute the two open ones.* Along $x$ the area under $x^2$ from −1 to 1 is $\tfrac23$, and the way along $y$ is 2 long. So $\int x^2 = \tfrac43$. For $x^2y^2$ it is $\tfrac23 \times \tfrac23 = \tfrac49$.

*Check.* A program added up four million little squares: 1.33333 and 0.44444, and for the four others zero in the first ten decimals.

*A trap.* Take the pattern $x^2 - \tfrac13$. The number $\tfrac13$ does not change under any move, so this pattern contains the first row too, and the door is open. Compute: $\tfrac43 - \tfrac13 \times 4 = 0$. Zero after all! But no move did it. We had chosen the number $\tfrac13$ to make it so. Make the square a little larger, and it is no longer zero. A zero from symmetry stays zero when you change the size.
:::

## Three things under one integral {#sec:see-three}

What has this to do with light? When light shakes a molecule, three things come together. There is the state in which the molecule *starts*. There is the *push* of the light. And there is the state in which it *ends*. Quantum mechanics makes one product of these three and takes its integral over all space:
$$ M = \int (\text{start}) \times (\text{push}) \times (\text{end}) \; \mathrm{d}\tau . $$ {#eq:see-three}
The share of the light that is taken goes with $M^2$. Volume P5 shows why. Here we need only the form. If $M$ is zero, the light cannot bring the molecule from this start to this end by this push.

The product of three things belongs to the product of their rows, and rows are multiplied place by place, as in Question 2 at the start of the chapter. (Chapter 7 does this with care, also for pairs.) So we ask: does the product of three rows contain the first one? @fig:see-product goes through it step by step.

::: figure fig:see-product {fig=f7-09-product-of-three width=1}
The row of the start times the row of the push times the row of the end, for water. When all products are 1, the first row is there and the door is open.
:::

There is a short way. Multiply a row with itself, place by place, and you get squares. No square is below zero, so the sum of them is not zero, and the first row is in the product. Multiply two *different* rows, and the sum over all moves is zero, because rows stand at right angles to each other (Chapter 6). Then the first row is not in it. So for two factors the rule is: *the integral is zero unless both have the same row.* For three factors, put two of them together first.

One of the three is nearly always simple. A molecule at rest is in its lowest state, and for a vibration this state is a bell (@sec:vib-bell). The bell has its top where the atoms are in their places, and it falls off in the same way for each pattern and its opposite. No move changes it. It is in the first row and does nothing to the product. With one step of a vibration the state is the bell times the pattern of this vibration, so it has the row of the vibration. What remains is a rule that you can keep in your head: **the row of the push must be the row of the vibration.** Both sections that follow live on this line.

## A hard no and a soft yes {#sec:see-size}

Read the second half of the sentence again. "If it does contain this row, symmetry says nothing on the size." It is easy to forget it, because it sounds like a remark for lawyers. It is not. Look at @fig:see-how-large. Both integrals there are allowed. One is large. The other is so small that no instrument would find it. The rows are the same in both.

::: figure fig:see-how-large {fig=f7-09-zero-but-how-large width=1}
Two products that symmetry allows. On the left the two bells lie on each other. On the right they are far apart, and hardly anything is left of the product.
:::

So the sentence gives two answers of a different kind. "Zero" is a hard answer. It needs no size, no spring and no computer, and no better calculation will ever change it, as long as the shape is right. "Not zero by symmetry" is a soft answer. It says: go and look.

::: figure fig:see-check-six {fig=f7-09-check-six-integrals width=1}
For the check: six patterns on a square. For which of them is the sum zero for sure?
:::

::: check chk:see-zero
1. In @fig:see-check-six, for which patterns must the integral be zero? Name a move for each of them.
2. In one of the six the plus and the minus cancel although no move carries the one to the other. Which one is it? What happens to the sum when you make the square larger?
3. In $\mathrm{C_{2v}}$ the start has the first row and the push the row $\mathrm{B_1}$. Which row must the end have, so that the integral need not be zero?
4. Somebody says: "The integral contains the first row, so the light will be taken strongly." What do you answer?
:::
