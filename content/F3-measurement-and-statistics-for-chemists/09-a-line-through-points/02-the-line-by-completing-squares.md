---
title: The line by completing squares
---

Two numbers are unknown, the constant $A$ and the slope $B$. Change one of them, and the best value of the other changes too. That is the only thing that makes the search tedious. A small trick takes it away.

## Move to the middle {#sec:fit-move-to-the-middle}

Look at the left part of @fig:fit-move-to-the-middle. The constant $A$ is the height of the line at $x = 0$, far to the left of all points. If you turn the line a little about its middle, $A$ jumps. Now move the vertical axis into the middle of the points. We measure each $x$ from the mean,
$$ X_i = x_i - \bar{x}, $$ {#eq:fit-shift}
and write $C$ for the height of the line there. Turn the line about this point, and $C$ stays where it is.

::: figure fig:fit-move-to-the-middle {fig=f3-09-move-to-the-middle width=1}
The same points and the same line. Left: the constant $A$ belongs to $x = 0$, where there is no point. Right: the axis stands at the mean of the $x$, 91.8. The height $C$ there does not depend on the slope. Data: [@kerr2019, Table 1], rounded.
:::

There is one thing to know about the $X_i$, and it does all the work: they add up to zero, as distances from a mean always do. That is @eq:sca-sum-of-distances.

::: derivation der:fit-line (The best line)
We look for the $C$ and the $B$ of the line $y = C + BX$ that make the sum of squares smallest.

1. The sum is $\sum (y_i - C - B X_i)^2$.
2. Write each bracket as $(y_i - C) - B X_i$ and multiply out:
$$ \sum (y_i - C)^2 - 2B \sum X_i (y_i - C) + B^2 \sum X_i^2. $$
3. In the middle term, $\sum X_i (y_i - C) = \sum X_i y_i - C \sum X_i$. The last sum is zero. So $C$ leaves this term, and what stays is a number that the points give us. We call it $S_{xy} = \sum X_i y_i$. In the same way we write $S_{xx} = \sum X_i^2$. The whole sum is now
$$ \sum (y_i - C)^2 + S_{xx} B^2 - 2 S_{xy} B. $$
The first part has only $C$ in it, and the rest has only $B$. We can deal with them one after the other.
4. The first part is the sum of the squared distances of the $y_i$ from one number $C$. It is smallest when $C$ is their mean, $C = \bar{y}$.
5. In the rest, complete the square:
$$ S_{xx} B^2 - 2 S_{xy} B = S_{xx}\left(B - \frac{S_{xy}}{S_{xx}}\right)^2 - \frac{S_{xy}^2}{S_{xx}}. $$
A square is never negative. So the smallest value comes when the bracket is zero, and that is at $B = S_{xy}/S_{xx}$.
6. Go back to the old axis. At $x = \bar{x}$ the line has the height $\bar{y}$, so $\bar{y} = A + B\bar{x}$.
:::

::: theorem thm:fit-line (The line of least squares)
Take $N$ points $(x_i, y_i)$ whose $x_i$ are not all equal, and let $X_i = x_i - \bar{x}$. There is exactly one best line $y = A + Bx$, and it has
$$ B = \frac{S_{xy}}{S_{xx}} = \frac{\sum X_i\,y_i}{\sum X_i^2}, \qquad A = \bar{y} - B\bar{x}. $$ {#eq:fit-slope}
:::

::: lean thm:fit-line
**A computer checked this.** Lean checked the theorem for any number of points. If a line has the smallest sum of squares, it is this one, and this one has it. It also checked how much worse any other line is: its sum is larger by two squares, one for the height at $\bar{x}$ and one for the slope. Nothing about the points went in, only that their $x_i$ are not all equal. So the proof does not say that a straight line is the right curve for them.
:::

If all $x_i$ are equal, then $S_{xx}$ is zero and the formula asks for a division by zero. It is right to refuse. Points that stand one above the other say nothing about a slope.

No step used the bell curve, and no step asked if the points come from a line at all. You can put any cloud of points into @eq:fit-slope and get a slope. What the slope is worth is the business of the next sections.

## Five points by hand {#sec:fit-by-hand}

::: example ex:fit-by-hand (The clock by hand)
The five points of the vitamin C clock have the sums $\sum x_i = 459$ and $\sum y_i = 626$, so $\bar{x} = 91.8$ and $\bar{y} = 125.2$. Make a table with one row for each point.

| $x_i$ | $y_i$ | $X_i$ | $X_i^2$ | $X_i\,y_i$ |
| --- | --- | --- | --- | --- |
| 42 | 46 | $-49.8$ | 2480.04 | $-2290.8$ |
| 56 | 72 | $-35.8$ | 1281.64 | $-2577.6$ |
| 83 | 120 | $-8.8$ | 77.44 | $-1056.0$ |
| 111 | 161 | 19.2 | 368.64 | 3091.2 |
| 167 | 227 | 75.2 | 5655.04 | 17,070.4 |
| **sum** | | 0 | 9862.8 | 14,237.2 |

The third column adds to zero. If yours does not, look for the slip there before you go on. Then
$$ B = \frac{\qty{14237.2}{}}{\qty{9862.8}{}} = \qty{1.4435}{}, \qquad A = \qty{125.2}{} - \qty{1.4435}{} \times \qty{91.8}{} = \qty{-7.3}{}. $$
The best line is $y = -7.3 + 1.444\,x$. This is line (c) of the last section. For each milligram of vitamin C the blue comes 1.44 s later.

Does it make sense? The line through the first and the last point has the slope 1.448, so we are close to it. At $x = 91.8$ the line has the height $-7.3 + 132.5 = 125.2$, as it must.
:::

Keep the digits of $B$ until the end. With $B = 1.4$ the constant would come out as $-3.3$ in place of $-7.3$, because the error of $B$ is multiplied by 91.8.

You can see the formula, too. Draw a rectangle from the mean point to each point. Its width is $X_i$, and its height is $y_i - \bar{y}$. The five areas add up to $S_{xy}$, for the $\bar{y}$ adds nothing: it is multiplied by $\sum X_i = 0$. Then draw a square on each width. The slope is all the rectangles over all the squares, as in @fig:fit-rectangles-and-squares.

::: figure fig:fit-rectangles-and-squares {fig=f3-09-rectangles-and-squares width=0.9}
The slope as one area over another. Left: for each point a rectangle from the mean point to it. Right: a square on the same width. The rectangles have 14,237 units of area together and the squares 9863, so the slope is 1.44. The last point brings more than half of both.
:::

The picture shows who has a say. The last point is 75 units out and brings more than half of the area. The point at 83 is only 9 units from the middle and brings next to nothing. For the slope, the ends count.

## Every best line goes through the mean {#sec:fit-mean-point}

Put $x = \bar{x}$ into @eq:fit-slope, and $y = \bar{y}$ comes out. So the best line goes through the point $(\bar{x}, \bar{y})$ for every set of points. This point works like the pin of a balance. @fig:fit-through-the-mean-point shows two experiments with it.

::: figure fig:fit-through-the-mean-point {fig=f3-09-through-the-mean-point width=1 interactive=far-point-pulls}
One point goes up by 40 s. Left: it is the point near the middle, and the line goes up by 8 s with nearly the old slope. Right: it is the last point, and the line goes up by 8 s in its middle and also turns, from the slope 1.44 to 1.75. The cross is the mean point of the new set. Dashed: the old line.
:::

In both cases the mean of the $y$ goes up by a fifth of 40 s, so the line is lifted by 8 s at the pin. The difference is the turning. A push at the end of a lever turns it, and a push close to the pin does not.

From this it also follows that the residuals of a best line add up to zero. The mean of the $y$ lies on the line at the mean of the $x$, so what is missing above is there below. Check it with the residuals of (c): $-7.3 - 1.5 + 7.5 + 8.1 - 6.8 = 0$. Keep it in mind as a test for your work. Of all lines through the mean point only one is the best, but a line whose residuals do not add up to zero is surely not.

## The same by machine {#sec:fit-by-machine}

For five points a pencil is enough. For fifty it is not, and a spreadsheet does the same sums. In a spreadsheet such as LibreOffice Calc or Excel, put the $x$ in A1 to A5 and the $y$ in B1 to B5. Then `SLOPE(B1:B5, A1:A5)` gives $B$ and `INTERCEPT(B1:B5, A1:A5)` gives $A$. Note the order: the $y$ come first. If you swap them, the sheet gives you another line and no warning.

Give it the numbers of the table as they are, 41.667 mg and 45.84 s and so on, and the machine finds
$$ B = \qty{1.448}{}\ \mathrm{s/mg}, \qquad A = \qty{-7.7}{}\ \mathrm{s}. $$
By hand, with rounded numbers, we had 1.444 and $-7.3$. The two differ by 0.3 percent in the slope. Was it wrong to round? That depends on how well five points know a slope. If they know it to 5 percent, then 0.3 percent is nothing.

::: check chk:the-line-by-completing-squares
1. Find the best line through (0, 1), (1, 2), (2, 6) and (3, 7) by hand.
2. In which case are the best line and the line through the first and last point the same?
3. All $y_i$ are changed from seconds to minutes. What happens to $B$ and to $A$?
4. You add a sixth point that lies exactly on the mean point. What happens to the line?
:::

So how well do five points know a slope? For this we go back to the residuals. The best line has made them as small as it can, and what is left is the scatter.
