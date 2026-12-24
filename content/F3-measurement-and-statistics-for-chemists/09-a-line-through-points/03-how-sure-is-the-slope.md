---
title: How sure is the slope
---

Suppose that Kerr and his colleagues had come back the next day and had timed the same five mixtures once more. The times would be a little different, and so would the best line. How different? We cannot send them back to the laboratory, but a computer can play the second day, and the third, and the thousandth.

The computer needs a true line. We give it one, $y = -7 + 1.45x$, and to each of the five heights on it we add an error from a bell with the standard deviation 8.6 s. Then we find the best line of these five points and forget how they were made. @fig:fit-many-lines shows thirty such lines, and the slopes of a thousand.

::: figure fig:fit-many-lines {fig=f3-09-many-lines width=1}
Simulated. Left: thirty days with the same true line and new errors, each with its best line. The dashed line stands at $\bar{x}$. Right: the slopes of a thousand such days. The red bar reaches 0.087 to both sides of the true slope, and about two in three slopes lie inside.
:::

The lines form a bow tie. At the mean of the $x$ they are close together, and they move apart on both sides. A line that is too steep starts too low. And the slopes form a bell of their own, around the true one, with a width of 0.087. In a real laboratory you have one day and one line. How can you find the width from five points?

## Each point has a vote {#sec:fit-votes}

Look once more at the formula of the slope, $B = \sum X_i y_i / S_{xx}$. The $X_i$ and $S_{xx}$ come from the amounts of vitamin C, and we know these well. Only the $y_i$ scatter. So the slope is a sum of the five times, each multiplied by a fixed number:
$$ B = \sum c_i\,y_i, \qquad c_i = \frac{X_i}{S_{xx}}. $$ {#eq:fit-votes}
The number $c_i$ is the vote of the point. If its time is one second longer, the slope goes up by $c_i$. @fig:fit-votes-of-the-points shows all five.

::: figure fig:fit-votes-of-the-points {fig=f3-09-votes-of-the-points width=0.9}
The votes of the five points of the clock. An arrow shows by how much the slope changes when this point goes up by one second, in thousandths of a second for each milligram. The votes add up to zero: push all points up together, and the slope stays.
:::

The beam rests at the mean of the $x$. The last point has the longest arm. One second more at 167 mg raises the slope by 0.0076, and one second more at 83 mg lowers it by 0.0009. You saw this at work in @fig:fit-through-the-mean-point.

The rest is the rule that squares add.

::: derivation der:fit-slope-error (The uncertainty of the slope)
Each $y_i$ has the same standard uncertainty $u$, the errors do not know of each other, and the $x_i$ have none.

1. The slope is $\sum c_i\,y_i$. An error of $y_i$ reaches the slope multiplied by $c_i$, so this point brings the piece $c_i u$.
2. The pieces are separate, so their squares add: $u_B^2 = \sum c_i^2 u^2 = u^2 \sum c_i^2$.
3. With $c_i = X_i/S_{xx}$ the sum is $\sum X_i^2/S_{xx}^2 = S_{xx}/S_{xx}^2 = 1/S_{xx}$.
:::

So
$$ u_B = \frac{u}{\sqrt{S_{xx}}}. $$ {#eq:fit-slope-error}
In words: the scatter of a point, divided by the width over which the points are spread. Volume P2 used this formula for the order of a reaction (@eq:fas-slope-error). To make $u_B$ smaller you can read better, take more points, or put them farther apart. The last way is often the cheapest.

::: lean der:fit-slope-error
**A computer checked this.** Lean checked @eq:fit-slope-error for any number of points whose $x_i$ are not all equal, and it checked @eq:fit-constant-error, further on, for the constant. Three things went in as they are: the $x_i$ have no error, each $y_i$ has the same uncertainty $u$, and no two errors depend on each other. The form of the scatter does not matter. Lean cannot see whether your points keep to this.
:::

## The scatter from the residuals {#sec:fit-n-minus-two}

And $u$, the scatter of a single point? If you have repeated the readings at one $x$, you know it from there. If not, the residuals give it. They show how far the points lie from the line:
$$ u = \sqrt{\frac{\sum d_i^2}{N - 2}}. $$ {#eq:fit-scatter}

Why $N - 2$? Take two points. The best line goes through both, both residuals are zero, and you learn nothing about the scatter. It would be wrong to say that there is none. With $N - 2$ the formula says $0/0$, and that is honest. The line has two numbers, $A$ and $B$, and it uses up two of the points to fix them. The third point is the first that can disagree. For a mean, which is one number, it was $N - 1$, for the same reason (@sec:sca-one-less). What is left, $N - 2$, is called the degrees of freedom. @fig:fit-third-point-disagrees draws the step from two points to three.

::: figure fig:fit-third-point-disagrees {fig=f3-09-third-point-disagrees width=0.9}
(a) Two points and their best line. No residual is left, whatever the scatter was. (b) A third point, and the best line of all three. Now there are residuals, and with them the first news about the scatter. The points are made up.
:::

For the clock the sum of squares is 223, so $u = \sqrt{223/3} = 8.6$ s, and
$$ u_B = \frac{\qty{8.6}{}}{\sqrt{\qty{9862.8}{}}} = \qty{0.087}{}. $$
The slope is $1.444 \pm 0.087$, good to 6 percent. That answers the question at the end of the last section. The rounding of the numbers moved the slope by 0.004, and this is one twentieth of $u_B$. It did no harm.

Many programs call $u_B$ the [standard error]{.idx} of the slope. It is the same thing.

## The constant stands far away {#sec:fit-constant-error}

The constant $A$ is made of two things, and both scatter.

::: derivation der:fit-constant-error (The uncertainty of the constant)
1. By @eq:fit-slope, $A = \bar{y} - B\bar{x}$.
2. The mean $\bar{y}$ has the uncertainty $u/\sqrt{N}$. The slope brings $\bar{x}\,u_B = \bar{x}\,u/\sqrt{S_{xx}}$.
3. Both are made of the same $y_i$. May we add their squares all the same? An error $e_i$ goes into $\bar{y}$ as $e_i/N$ and into $B$ as $c_i e_i$. The mean of the product is $\sum c_i u^2/N$, and it is zero, since the votes add up to zero. A push that lifts the line does not turn it. So the squares add:
$$ u_A^2 = u^2\left(\frac{1}{N} + \frac{\bar{x}^2}{S_{xx}}\right). $$ {#eq:fit-constant-error}
:::

For the clock the two pieces are 3.9 s and 8.0 s, and together $u_A = 8.9$ s. So the constant is $-7.3 \pm 8.9$ s. The five points know the height of the line in their middle to 4 s, and at zero, where none of them stands, only half as well (@fig:fit-constant-far-away).

::: figure fig:fit-constant-far-away {fig=f3-09-constant-far-away width=0.9}
The band shows how well the height of the line is known at each $x$, one uncertainty to each side. It is narrowest at the mean of the $x$. The constant $A$ is the height at $x = 0$. Data: [@kerr2019, Table 1], rounded.
:::

Is the constant different from zero? With no vitamin C the blue should come at once, so we expect zero. We found $-7.3$. A negative time makes no sense, and it may look like a mistake. But zero is less than one uncertainty away. The points agree with a line through zero, and they would agree as well with one that starts at $+5$ s. A constant without its uncertainty tells you nothing.

## Is it one? Is it two? {#sec:fit-is-it-one}

Now you can ask a slope a question. Divide the distance from the value that you have in mind by the uncertainty. @fig:fit-slope-with-bar does it for the two slopes of this part.

::: example ex:fit-norris (Two monitors for ozone)
NIST compared its own reading of ozone with that of another instrument, at 36 concentrations. That gives 36 pairs. If the instruments agree, the slope of one against the other is 1 and the constant is 0. The best line has [@nistnorris]
$$ B = \qty{1.00212}{} \pm \qty{0.00043}{}, \qquad A = \qty{-0.26}{} \pm \qty{0.23}{}. $$

**The constant.** Zero is $0.26/0.23 = 1.1$ uncertainties away. The readings agree with zero.

**The slope.** One is $0.00212/0.00043 = 4.9$ uncertainties away. For a bell this happens by chance about once in a million times. The two instruments do not agree: one reads 0.2 percent more than the other.

Does it matter? If you need the ozone to 5 percent, it does not. The statistics tell you that there is a difference. If it is large enough to care about, that you decide by what the number is for.
:::

::: figure fig:fit-slope-with-bar {fig=f3-09-slope-with-bar width=0.9}
Three questions to two slopes. The axis counts how many uncertainties the slope lies from the asked value. The grey zone goes to 2. Data: [@nistnorris] for ozone, and @ex:fas-order-iodine for iodide.
:::

With few points there is one more thing to mind. Volume P2 found the order of a reaction in iodide from five glasses, as the slope 2.30 with $u_B = 0.17$. The authors of the measurement write 2. The distance is $0.30/0.17 = 1.8$ uncertainties. For a bell, a distance of 1.8 or more has a chance of 8 percent. But the 0.17 was itself found from five residuals, and with only three degrees of freedom it can easily be too small. Student's table takes care of that. You used it for means in Chapter 7, and it works for slopes too, with $N - 2$ in place of $N - 1$. A range that holds the true slope in 95 of 100 cases is
$$ B \pm t_{95}\,u_B, $$ {#eq:fit-interval}
and $t_{95}$ depends on the degrees of freedom:

| $N - 2$ | 1 | 2 | 3 | 4 | 5 | 10 | 34 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $t_{95}$ | 12.71 | 4.30 | 3.18 | 2.78 | 2.57 | 2.23 | 2.03 |

For the order this gives $2.30 \pm 3.18 \times 0.17$, or 1.8 to 2.8. Two lies inside (@fig:fit-order-interval). So does two and a half. The five glasses rule out the orders one and three, and they cannot say more. With Student's table the chance of a distance like ours is 18 percent, and not 8.

::: figure fig:fit-order-interval {fig=f3-09-order-interval width=0.8}
The five glasses of @ex:fas-order-iodine: $x$ is the logarithm of the amount of iodide, and $y$ that of the rate. The wedge holds all slopes from 1.8 to 2.8. The dashed line has the slope 2.
:::

Look at the first number of the table. With three points $t_{95}$ is 12.7. A line through three points nearly always looks good, and it tells you nearly nothing about its own quality.

::: simulation sim:fit-fitline (The clock on a thousand days) {sim=fitline}
The program plays the days of @fig:fit-many-lines and gives you the choice of the points. Without any change it takes the five amounts of the clock. On each day it finds the slope and its $u_B$ from the residuals, as you would, and it counts how often the true slope lies inside.

- A day with five points: how often does $\pm u_B$ hold the true slope? For a bell it would be 68 times in 100. Where do the missing ones go?
- Now you may keep only three of the five amounts. Leave out two in the middle with `-x 42,83,167`, or the two ends with `-x 56,83,111`. Look at the arrows in @fig:fit-votes-of-the-points and guess how much each choice costs you. Then run both.
- You have ten points for a line from 1 to 10. Find places for them that make the scatter of the slopes as small as you can, for example with `-x 1,2,3,4,5,6,7,8,9,10` as a start. Would you also trust these places in a laboratory?
:::

## The sheet knows it too {#sec:fit-linest}

`SLOPE` gives the slope and keeps silent about its uncertainty. Ask `LINEST(B1:B5, A1:A5, TRUE, TRUE)`, and you get a block of ten numbers without any names. @fig:fit-sheet-linest gives the names. (In some programs you have to mark two columns and five rows first and finish with Ctrl, Shift and Enter.)

::: figure fig:fit-sheet-linest {fig=f3-09-sheet-linest width=1}
What `LINEST` says about the clock, with the numbers that are not rounded. The left column belongs to the slope and the right one to the constant. The number 334 compares the line with the rest; we do not need it here. Data: [@kerr2019, Table 1].
:::

The block says $B = 1.448 \pm 0.079$ and $A = -7.7 \pm 8.1$, with $u = 7.9$ s from 3 degrees of freedom. By hand we had $1.444 \pm 0.087$. Write the slope as 1.45(8) s/mg.

::: check chk:how-sure-is-the-slope
1. You read each point twice as well as before. What happens to $u_B$? You spread the points over twice the width. What happens then?
2. A line through ten points has $S_{xx} = 82.5$ mL² and $u = 0.058$ g. How large is $u_B$?
3. Someone fits three points and reports the slope $5.0 \pm 0.4$. Which range holds the true slope in 95 of 100 cases?
4. A new scale is compared with an old one. The slope is $0.9991 \pm 0.0006$ and the constant $0.03 \pm 0.01$ g. Which of the two should worry you?
:::

All of this rests on three conditions. The points come from a line. They all scatter alike. And no error knows of another. The formulas do not test them. They hand you a $u_B$ for any set of points, also for a circle. The residuals can do the test.
